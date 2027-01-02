# Знакомство с Microsoft Agent Framework

![Agent Framework](../../../translated_images/ru/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Введение

В этом уроке мы рассмотрим:

- Понимание Microsoft Agent Framework: ключевые возможности и ценность  
- Знакомство с ключевыми концепциями Microsoft Agent Framework
- Продвинутые шаблоны MAF: рабочие процессы, промежуточное ПО и память

## Цели обучения

После завершения этого урока вы будете знать, как:

- Создавать готовых к промышленной эксплуатации ИИ-агентов с помощью Microsoft Agent Framework
- Применять основные возможности Microsoft Agent Framework в своих сценариях использования агентных систем
- Использовать продвинутые шаблоны, включая рабочие процессы, промежуточное ПО и наблюдаемость

## Примеры кода 

Примеры кода для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) находятся в этом репозитории в файлах `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Знакомство с Microsoft Agent Framework

![Введение в Framework](../../../translated_images/ru/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — это унифицированная платформа Microsoft для создания ИИ-агентов. Она достаточно гибка, чтобы охватывать широкий спектр сценариев использования агентных систем в промышленной эксплуатации и исследовательской среде, в том числе:

- **Последовательная оркестрация агентов** в сценариях, где необходимы пошаговые рабочие процессы.
- **Параллельная оркестрация** в сценариях, где агенты должны выполнять задачи одновременно.
- **Оркестрация группового чата** в сценариях, где агенты могут совместно работать над одной задачей.
- **Оркестрация с передачей задач** в сценариях, где агенты передают задачу друг другу по мере выполнения подзадач.
- **Оркестрация типа Magnetic** в сценариях, где агент-менеджер создает и изменяет список задач и координирует работу подчиненных агентов для выполнения задачи.

Для промышленной эксплуатации ИИ-агентов MAF также включает возможности для:

- **Наблюдаемости** с помощью OpenTelemetry: отслеживаются все действия ИИ-агента, включая вызовы инструментов, этапы оркестрации и потоки рассуждений, а также осуществляется мониторинг производительности с помощью панелей мониторинга Microsoft Foundry.
- **Безопасности** благодаря нативному размещению агентов в Microsoft Foundry, включающему такие средства контроля безопасности, как ролевой доступ, обработка частных данных и встроенная защита контента.
- **Надежности**: потоки и рабочие процессы агентов можно приостанавливать, возобновлять и восстанавливать после ошибок, что позволяет выполнять более длительные процессы.
- **Контроля**: поддерживаются рабочие процессы с участием человека, в которых задачи помечаются как требующие одобрения человеком.

Microsoft Agent Framework также ориентирована на совместимость благодаря следующим возможностям:

- **Независимость от облака** — агенты могут работать в контейнерах, локально и в нескольких облачных средах.
- **Независимость от поставщика** — агенты могут создаваться с помощью предпочитаемого вами SDK, включая Azure OpenAI и OpenAI
- **Интеграция открытых стандартов** — агенты могут использовать такие протоколы, как Agent-to-Agent(A2A) и Model Context Protocol (MCP), для обнаружения и использования других агентов и инструментов.
- **Плагины и коннекторы** — можно подключаться к службам данных и памяти, таким как Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Рассмотрим, как эти возможности применяются к некоторым основным концепциям Microsoft Agent Framework.

Запускайте код Microsoft Agent Framework локально, развертывайте его в Microsoft Foundry как размещенного агента или подключайте его к агенту запросов Foundry. При использовании агента запросов оркестрацией этого агента управляет Foundry; при развертывании размещенного агента оркестрацией управляет ваш код, а Foundry отвечает за размещение. Чтобы отделить выбор платформы от выбора среды выполнения и размещения, ознакомьтесь с разделом [Краткий обзор типов агентов Microsoft в уроке 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

## Ключевые концепции Microsoft Agent Framework

### Агенты

![Agent Framework](../../../translated_images/ru/agent-components.410a06daf87b4fef.webp)

**Создание агентов**

Чтобы создать агента, нужно определить службу логического вывода (поставщика LLM),
набор инструкций, которым должен следовать ИИ-агент, и назначенный ему `name`.
Перед запуском этих примеров установите зависимости курса и настройте проект Microsoft Foundry,
следуя [руководству по настройке курса](../00-course-setup/README.md).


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

Пример для отдельной конечной точки Azure OpenAI см. в [примере Azure OpenAI из урока 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework также включает два клиента OpenAI. Они различаются тем, какой
API вызывают:

• **`OpenAIChatClient`**: использует Responses API — более новый API, который в этом курсе применяется для агентов и инструментов.

• **`OpenAIChatCompletionClient`**: использует Chat Completions API — более старый API в стиле «отправить сообщения, получить ответ», который до сих пор используется во многих существующих приложениях.

В этом курсе оба клиента подключаются к развернутой модели в Microsoft Foundry. Им передаются
значения `azure_endpoint` и `credential` с помощью значений `AZURE_OPENAI_ENDPOINT` и
`AZURE_OPENAI_DEPLOYMENT` из [руководства по настройке курса](../00-course-setup/README.md):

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

Если не уверены, какой вариант выбрать, выберите `OpenAIChatClient`. Значение `model` — это
имя развертывания в Foundry, поэтому на него распространяется
[график вывода моделей Foundry из эксплуатации](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
а не график OpenAI.

Для конечной точки Chat Completions, совместимой с OpenAI, укажите ее базовый URL-адрес и модель.
Для этого примера с [MiniMax](https://platform.minimaxi.com/) также требуется `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Пример использования удаленных агентов с протоколом A2A см. в [примере A2A из урока 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

Для каждого запуска агента можно также задать параметры, например `max_tokens`, используемые агентом, `tools`, которые агент может вызывать, и даже сам `model`, используемый для агента.

Это полезно в случаях, когда для выполнения задачи пользователя требуются определенные модели или инструменты.

**Инструменты**

Инструменты можно задавать при определении агента:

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
состояние диалога между ходами. Запуск без сеанса не передает контекст
следующему запуску.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Затем можно сериализовать сеанс, чтобы сохранить его для дальнейшего использования:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Промежуточное ПО агента**

Агенты взаимодействуют с инструментами и LLM, чтобы выполнять задачи пользователей. В некоторых сценариях требуется выполнять действия или отслеживать происходящее между этими взаимодействиями. Промежуточное ПО агента позволяет делать это с помощью:

*Промежуточное ПО функций*

Это промежуточное ПО позволяет выполнить действие между агентом и вызываемой им функцией или инструментом. Например, его можно использовать для ведения журнала вызовов функции.

В приведенном ниже коде `next` определяет, следует ли вызвать следующее промежуточное ПО или саму функцию.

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

*Промежуточное ПО чата*

Это промежуточное ПО позволяет выполнить действие или вести журнал между агентом и запросами к LLM.

Оно содержит важную информацию, например `messages`, отправляемые службе ИИ.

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

**Память агента**

В [уроке о памяти агента](../13-agent-memory/README.md) вы узнали, почему память важна:
она позволяет агенту помнить, что вы ему рассказывали, и избавляет вас от необходимости повторяться.
Microsoft Agent Framework предоставляет три строительных блока памяти, каждый из которых
основан на предыдущем. Не обязательно использовать все три сразу. Начните с сеансов и
добавляйте остальные, когда они понадобятся вашему агенту.

*Кратковременная память с помощью сеансов*

**Сеанс** хранит историю одного диалога. Представьте его как блокнот, который агент
ведет во время беседы. Сеансы уже рассматривались выше, в разделе «Сеансы агента»:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Ничего дополнительно настраивать не нужно. Agent Framework хранит сообщения в сеансе
за вас, используя встроенный **поставщик истории** (компонент, который загружает и сохраняет сообщения)
под названием `InMemoryHistoryProvider`. Этот блокнот хранится только до завершения работы программы.

*Сохранение диалога для дальнейшего использования*

Чтобы продолжить диалог после перезапуска приложения, сохраните сеанс и загрузите его снова.
`to_dict()` преобразует сеанс, включая его историю, в обычные данные, которые можно сохранить в формате JSON:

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

Агент может ответить «Лиссабон», потому что в восстановленном сеансе по-прежнему хранятся
предыдущие сообщения. В реальном приложении сохраненный сеанс каждого пользователя обычно хранился бы в базе данных,
а не в локальном файле.

*Долговременная память с помощью поставщиков контекста*

Иногда агенту нужно помнить факты в рамках *разных* диалогов, например о любимом месте в самолете
путешественника. Этим занимается **поставщик контекста**. Это небольшой класс с
двумя хуками, которые Agent Framework вызывает при каждом запуске:

• **`before_run`**: выполняется до вызова модели. Используйте его, чтобы добавить сведения, которые агент должен помнить, например: «Этот путешественник предпочитает место у окна».

• **`after_run`**: выполняется после ответа модели. Используйте его, чтобы находить новые факты, которые стоит сохранить.

Вот небольшой поставщик, который запоминает один вид предпочтений:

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

Чтобы использовать его, передайте поставщика в `as_agent()` вместе с тем же `client`, который вы создали в
начале этого урока:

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

Второй запуск начинает новый сеанс, поэтому агент не видит первый диалог. При этом он
по-прежнему рекомендует место у окна, потому что `before_run` добавил сохраненное предпочтение
в инструкции агента. Сеансы также продолжают работать как прежде: Agent Framework автоматически добавляет
встроенный поставщик истории, если вы не укажете собственный.

В этом примере предпочтения хранятся в памяти для всех пользователей — для обучения этого достаточно.
В реальном приложении их следовало бы сохранять для каждого пользователя отдельно в базе данных. Готовые службы памяти подключаются
таким же образом. Например, дополнительный пакет `agent-framework-mem0` (на момент написания статьи
находящийся в предварительной версии) предоставляет `Mem0ContextProvider`, который хранит воспоминания в
[Mem0](../13-agent-memory/README.md#mem0).

**Наблюдаемость агентов**

Наблюдаемость важна для создания надежных и удобных в сопровождении агентных систем. MAF интегрируется с OpenTelemetry, обеспечивая трассировку и метрики для улучшения наблюдаемости.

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

MAF предлагает рабочие процессы с заранее определенными шагами для выполнения задач, в которых ИИ-агенты выступают компонентами этих шагов.

Рабочие процессы состоят из различных компонентов, обеспечивающих более эффективное управление потоком выполнения. Они также позволяют выполнять **оркестрацию нескольких агентов** и **создавать контрольные точки** для сохранения состояния рабочего процесса.

Основные компоненты рабочего процесса:

**Исполнители**

Исполнители получают входные сообщения, выполняют назначенные им задачи, а затем создают выходное сообщение. Это продвигает рабочий процесс к выполнению общей задачи. Исполнителями могут быть ИИ-агенты или пользовательская логика.

**Ребра**

Ребра задают поток сообщений в рабочем процессе. Они бывают следующих видов:

*Прямые ребра* — простые соединения один к одному между исполнителями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Условные ребра* — активируются при выполнении определенного условия. Например, если номера в отеле недоступны, исполнитель может предложить другие варианты.

*Ребра переключения* — направляют сообщения разным исполнителям в зависимости от заданных условий. Например, если клиент, планирующий поездку, имеет приоритетный доступ, его задачи будут обрабатываться в другом рабочем процессе.

*Ребра разветвления* — отправляют одно сообщение нескольким получателям.

*Ребра объединения* — собирают несколько сообщений от разных исполнителей и отправляют их одному получателю.

**События**

Проверяйте `event.type` у каждого `WorkflowEvent`, чтобы узнать, что произошло:

- `started` — выполнение рабочего процесса начинается
- `output` — рабочий процесс создает выходные данные в `event.data`
- `failed` — рабочий процесс завершается с ошибкой
- `executor_invoked` — исполнитель начинает обработку
- `executor_completed` — исполнитель завершает обработку
- `request_info` — исполнитель запрашивает ввод. Используйте `event.request_id`, чтобы отправить ответ.

## Продвинутые шаблоны MAF

В разделах выше описаны ключевые концепции Microsoft Agent Framework. При создании более сложных агентов рассмотрите следующие продвинутые шаблоны:

- **Комбинирование промежуточного ПО**: объединяйте несколько обработчиков промежуточного ПО (ведение журнала, аутентификация, ограничение частоты запросов) с помощью промежуточного ПО функций и чата, чтобы точно управлять поведением агента.
- **Создание контрольных точек рабочего процесса**: используйте события и сериализацию рабочего процесса, чтобы сохранять и возобновлять длительные процессы работы агентов.
- **Динамический выбор инструментов**: сочетайте RAG по описаниям инструментов с регистрацией инструментов MAF, чтобы предоставлять только релевантные инструменты для каждого запроса.
- **Передача задач между несколькими агентами**: используйте ребра рабочего процесса и условную маршрутизацию для организации передачи задач между специализированными агентами.

## Размещение агентов LangChain / LangGraph в Microsoft Foundry

Microsoft Agent Framework **совместим с другими фреймворками** — вы не ограничены агентами, написанными с помощью MAF. Если у вас уже есть агент, созданный с помощью **LangChain** или **LangGraph**, вы можете запускать его как **размещённого агента Microsoft Foundry**, чтобы Foundry управляла средой выполнения, сеансами, масштабированием, удостоверением и конечными точками протоколов, а логика агента оставалась в LangGraph.

Это реализуется с помощью пакета `langchain_azure_ai.agents.hosting`, который предоставляет скомпилированный граф LangGraph через те же протоколы, которые используют размещённые агенты Foundry.

**1. Установите дополнительный пакет для размещения:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Дополнительный пакет `hosting` устанавливает библиотеки протоколов Foundry: `azure-ai-agentserver-responses` (конечную точку `/responses`, совместимую с OpenAI) и `azure-ai-agentserver-invocations` (универсальную конечную точку `/invocations`).

**2. Выберите протокол размещения:**

| Протокол | Класс хоста | Конечная точка | Используйте, если |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Вам нужны совместимый с OpenAI чат, потоковая передача, история ответов и ведение цепочек сообщений — рекомендуемый вариант по умолчанию для диалоговых агентов. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Вам нужна пользовательская структура JSON, конечная точка в стиле веб-перехватчика или недиалоговая обработка. |

Поскольку **Responses API — основной API для разработки агентов в Foundry**, для большинства агентов начните с `ResponsesHostServer`.

**3. Настройте переменные среды** (сначала `az login`, чтобы `DefaultAzureCredential` мог пройти аутентификацию):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когда позднее агент будет работать как размещённый агент в Foundry, платформа автоматически добавит `FOUNDRY_PROJECT_ENDPOINT`.

**4. Предоставьте агент LangGraph через протокол Responses:**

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

- **Диалоги**: клиенты продолжают диалог, передавая `previous_response_id` или идентификатор `conversation`. Если граф скомпилирован с контрольной точкой LangGraph, Foundry связывает состояние диалога с контрольной точкой (в рабочей среде используйте постоянный механизм контрольных точек; `MemorySaver` подходит для локального тестирования).
- **Человек в контуре**: если граф использует `interrupt()` LangGraph, `ResponsesHostServer` отображает ожидающее прерывание как элемент `function_call` / `mcp_approval_request` Responses, а клиенты возобновляют работу с соответствующим `function_call_output` / `mcp_approval_response`.
- **Развертывание в Foundry**: этот локальный пример `ResponsesHostServer` сам по себе не является шаблоном развертывания в Foundry. Чтобы выполнить фактическое развертывание, следуйте актуальному [краткому руководству по размещённым агентам](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), выберите путь LangChain/LangGraph и используйте поддерживаемый [пример размещённого агента Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Для развертывания требуются роль **Диспетчер проекта Foundry** и дополнительные предварительные условия проекта; перед подготовкой ресурсов ознакомьтесь с шаблоном.

Рабочая локальная версия этого примера находится в файле [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Полное руководство по размещению LangGraph, включая протокол Invocations, пользовательские схемы запросов и устранение неполадок, см. в статье [Размещение агентов LangGraph как размещённых агентов Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примеры кода 

Примеры кода для Microsoft Agent Framework находятся в этом репозитории в файлах `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Остались вопросы о Microsoft Agent Framework?

Присоединяйтесь к [Discord-серверу Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.
## Предыдущий урок

[Память для ИИ-агентов](../13-agent-memory/README.md)

## Следующий урок

[Создание агентов для работы с компьютером (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->