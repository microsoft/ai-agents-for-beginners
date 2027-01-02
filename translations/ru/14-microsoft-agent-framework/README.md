# Изучаем Microsoft Agent Framework

![Agent Framework](../../../translated_images/ru/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Введение

В этом уроке рассматриваются:

- Знакомство с Microsoft Agent Framework: ключевые возможности и преимущества  
- Основные понятия Microsoft Agent Framework
- Расширенные шаблоны MAF: рабочие процессы, промежуточное ПО и память

## Цели обучения

После прохождения этого урока вы будете знать, как:

- Создавать готовых к эксплуатации ИИ-агентов с помощью Microsoft Agent Framework
- Применять основные возможности Microsoft Agent Framework в своих сценариях использования агентного ИИ
- Использовать расширенные шаблоны, включая рабочие процессы, промежуточное ПО и наблюдаемость

## Примеры кода 

Примеры кода для [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можно найти в этом репозитории в `xx-python-agent-framework` и `xx-dotnet-agent-framework` файлах.

## Знакомство с Microsoft Agent Framework

![Обзор Agent Framework](../../../translated_images/ru/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) — это унифицированная платформа Microsoft для создания ИИ-агентов. Она достаточно гибкая для решения самых разных задач с агентным ИИ, встречающихся как в производственной среде, так и в исследованиях, включая:

- **Оркестрация последовательных агентов** для сценариев, требующих пошаговых рабочих процессов.
- **Параллельная оркестрация** для сценариев, в которых агенты должны выполнять задачи одновременно.
- **Оркестрация группового чата** для сценариев, в которых агенты могут совместно работать над одной задачей.
- **Оркестрация с передачей задач** для сценариев, в которых агенты передают задачу друг другу по мере выполнения подзадач.
- **Магнитная оркестрация** для сценариев, в которых агент-менеджер создает и изменяет список задач и координирует работу субагентов для выполнения задачи.

Для запуска ИИ-агентов в производственной среде MAF также предлагает возможности для:

- **Наблюдаемости** с помощью OpenTelemetry, позволяющей отслеживать каждое действие ИИ-агента, включая вызовы инструментов, этапы оркестрации и потоки рассуждений, а также контролировать производительность с помощью панелей мониторинга Microsoft Foundry.
- **Безопасности** за счет размещения агентов непосредственно в Microsoft Foundry, где предусмотрены такие средства защиты, как управление доступом на основе ролей, обработка закрытых данных и встроенные механизмы обеспечения безопасности контента.
- **Отказоустойчивости** поскольку потоки и рабочие процессы агентов можно приостанавливать, возобновлять и восстанавливать после ошибок, что позволяет выполнять длительные процессы.
- **Управления** поскольку поддерживаются рабочие процессы с участием человека, в которых задачи помечаются как требующие подтверждения человеком.

Microsoft Agent Framework также ориентирована на совместимость благодаря:

- **Независимости от облачной платформы** — агенты могут работать в контейнерах, локально и в разных облачных средах.
- **Независимости от поставщика** — агенты можно создавать с помощью предпочитаемого вами SDK, включая Azure OpenAI и OpenAI.
- **Поддержке открытых стандартов** — агенты могут использовать такие протоколы, как Agent-to-Agent(A2A) и Model Context Protocol (MCP) для поиска других агентов и инструментов и взаимодействия с ними.
- **Подключаемые модули и коннекторы** — можно подключаться к хранилищам данных и службам памяти, например Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Рассмотрим, как эти возможности применяются к основным понятиям Microsoft Agent Framework.

Запускайте код Microsoft Agent Framework локально, развертывайте его в Microsoft Foundry в качестве размещенного агента или подключайте его к агенту подсказок Foundry. При использовании агента подсказок оркестрацией этого агента управляет Foundry; при развертывании размещенного агента оркестрацией управляет ваш код, а Foundry отвечает за размещение. Ознакомьтесь с обзором [типов агентов Microsoft в уроке 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) чтобы отделить выбор платформы от выбора среды выполнения и размещения.

## Основные понятия Microsoft Agent Framework

### Агенты

![Agent Framework](../../../translated_images/ru/agent-components.410a06daf87b4fef.webp)

**Создание агентов**

Чтобы создать агента, нужно определить службу инференса (поставщика LLM), набор
инструкций, которым должен следовать ИИ-агент, и назначенный ему `name`.
Установите зависимости курса и настройте проект Microsoft Foundry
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

Если вы используете отдельную конечную точку Azure OpenAI, см. пример [Azure OpenAI из урока 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

В Agent Framework также есть два клиента OpenAI. Различие между ними заключается в том, какой
API они вызывают:

• **`OpenAIChatClient`**: Использует Responses API — более новый API, который в этом курсе применяется для работы с агентами и инструментами.

• **`OpenAIChatCompletionClient`**: Использует Chat Completions API — более старый API по модели «отправить сообщения и получить ответ», который до сих пор используется во многих существующих приложениях.

В этом курсе оба клиента подключаются к развернутой модели в Microsoft Foundry. Передайте
им `azure_endpoint` и `credential`, используя значения `AZURE_OPENAI_ENDPOINT` и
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

Если вы не уверены, что выбрать, выберите `OpenAIChatClient`. Значение `model` — это
имя развернутой модели в Foundry, поэтому на него распространяется
[график вывода моделей Foundry из эксплуатации](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
, а не OpenAI.

Для конечной точки Chat Completions, совместимой с OpenAI, укажите ее базовый URL-адрес и модель.
Для этого [MiniMax](https://platform.minimaxi.com/) примера также требуется `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Пример удаленных агентов, использующих протокол A2A, см. в [примере A2A из урока 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Запуск агентов**

Используйте `agent.run()` для получения полного ответа. Чтобы получать обновления по мере их поступления,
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

Для каждого запуска агента можно также задать параметры, например `max_tokens` используемые агентом, `tools` которые агент может вызывать, и даже `model` саму модель, используемую агентом.

Это полезно, когда для выполнения задачи пользователя требуются определенные модели или инструменты.

**Инструменты**

Инструменты можно определить как при создании агента:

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

так и при его запуске:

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

Затем сеанс можно сериализовать и сохранить для дальнейшего использования:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Промежуточное ПО агента**

Агенты взаимодействуют с инструментами и LLM, чтобы выполнять задачи пользователей. В некоторых сценариях необходимо выполнять действия или отслеживать происходящее между такими взаимодействиями. Промежуточное ПО агента позволяет делать это с помощью следующих механизмов:

*Промежуточное ПО функций*

Это промежуточное ПО позволяет выполнять действие между агентом и вызываемым им инструментом/функции. Например, его можно использовать для ведения журнала вызовов функций.

В приведенном ниже коде `next` определяет, следует ли вызывать следующее промежуточное ПО или непосредственно функцию.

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

Это промежуточное ПО позволяет выполнять действие или вести журнал между агентом и запросами, отправляемыми в LLM.

Здесь содержится важная информация, например `messages` данные, отправляемые службе ИИ.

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

В уроке [«Память агента»](../13-agent-memory/README.md)вы узнали, почему память важна:
она позволяет агенту запоминать ваши слова, чтобы вам не приходилось повторять их.
Microsoft Agent Framework предоставляет три строительных блока памяти, каждый из которых
основан на предыдущем. Использовать сразу все три не обязательно. Начните с сеансов и
добавьте остальные, когда они понадобятся вашему агенту.

*Кратковременная память с помощью сеансов*

Сеанс **сеанс** хранит историю одного диалога. Представьте его как блокнот, который агент
ведет во время беседы. Сеансы уже рассматривались выше, в разделе «Сеансы агента»:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Ничего дополнительно настраивать не нужно. Agent Framework сохраняет сообщения в сеансе
за вас с помощью встроенного **поставщика истории** (— компонента, который загружает и сохраняет сообщения)
под названием `InMemoryHistoryProvider`. Этот блокнот существует только во время работы программы.

*Сохранение диалога для дальнейшего использования*

Чтобы продолжить диалог после перезапуска приложения, сохраните сеанс, а затем загрузите его снова.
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

Агент может ответить «Лиссабон», потому что восстановленный сеанс по-прежнему содержит предыдущие
сообщения. Обычно в реальном приложении для каждого пользователя сохраняют отдельный сеанс в базе данных,
а не в локальном файле.

*Долговременная память с помощью поставщиков контекста*

Иногда агенту нужно помнить факт в течение *разных* диалогов, например
любимое место путешественника. Для этого служит **поставщик контекста** . Это небольшой класс с
двумя методами, которые Agent Framework вызывает при каждом запуске:

• **`before_run`**: Вызывается перед обращением к модели. Используйте его, чтобы добавить сведения, которые агенту следует помнить, например: «Этот путешественник предпочитает место у окна».

• **`after_run`**: Вызывается после ответа модели. Используйте его, чтобы выявлять новые факты, которые стоит сохранить.

Вот простой поставщик, который запоминает один тип предпочтений:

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

Чтобы использовать его, передайте поставщика в `as_agent()` вместе с тем же `client` , который вы создали в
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

Для второго запуска создается новый сеанс, поэтому он не видит первый диалог. Но
агент по-прежнему предлагает место у окна, поскольку `before_run` добавил сохраненное предпочтение
в свои инструкции. Сеансы тоже продолжают работать как прежде: Agent Framework автоматически добавляет
встроенный поставщик истории, если вы не указали собственный.

В этом примере предпочтения хранятся в памяти для всех пользователей — для обучения этого достаточно.
В реальном приложении их следует сохранять в базе данных отдельно для каждого пользователя. Готовые службы памяти подключаются
таким же образом. Например, дополнительный пакет `agent-framework-mem0` пакет (предварительная версия
на момент написания) предоставляет `Mem0ContextProvider`, в котором воспоминания хранятся в
[Mem0](../13-agent-memory/README.md#mem0).

**Наблюдаемость агентов**

Наблюдаемость важна для создания надежных и удобных в сопровождении систем с агентным ИИ. MAF интегрируется с OpenTelemetry, предоставляя трассировки и метрики для повышения наблюдаемости.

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

MAF предлагает рабочие процессы с заранее определенными шагами для выполнения задачи, в которых ИИ-агенты могут выступать компонентами.

Рабочие процессы состоят из разных компонентов, обеспечивающих более эффективное управление потоком выполнения. Кроме того, рабочие процессы позволяют выполнять **оркестрацию нескольких агентов** и **создавать контрольные точки** для сохранения состояния рабочего процесса.

К основным компонентам рабочего процесса относятся:

**Исполнители**

Исполнители получают входные сообщения, выполняют назначенные задачи, а затем формируют выходное сообщение. Это продвигает рабочий процесс к выполнению общей задачи. Исполнителями могут быть как ИИ-агенты, так и пользовательская логика.

**Связи**

Связи задают поток сообщений в рабочем процессе. Они бывают следующих типов:

*Прямые связи* — простые соединения «один к одному» между исполнителями:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условные связи* — активируются при выполнении определенного условия. Например, если номера в отеле недоступны, исполнитель может предложить другие варианты.

*Связи типа switch-case* — направляют сообщения разным исполнителям в зависимости от заданных условий. Например, если у клиента, планирующего поездку, есть приоритетный доступ, его задачи будут обрабатываться в другом рабочем процессе.

*Связи с разветвлением* — отправляют одно сообщение нескольким получателям.

*Связи со слиянием* — собирают несколько сообщений от разных исполнителей и отправляют их одному получателю.

**События**

Для повышения наблюдаемости рабочих процессов MAF предоставляет встроенные события выполнения, включая:

- `WorkflowStartedEvent`  — запуск рабочего процесса
- `WorkflowOutputEvent` — формирование выходных данных рабочим процессом
- `WorkflowErrorEvent` — возникновение ошибки в рабочем процессе
- `ExecutorInvokeEvent`  — начало обработки исполнителем
- `ExecutorCompleteEvent`  — завершение обработки исполнителем
- `RequestInfoEvent` — отправку запроса

## Расширенные шаблоны MAF

В разделах выше рассмотрены основные понятия Microsoft Agent Framework. По мере создания более сложных агентов можно использовать следующие расширенные шаблоны:

- **Комбинирование промежуточного ПО**: Объединяйте несколько обработчиков промежуточного ПО в цепочку (ведение журналов, аутентификация, ограничение частоты запросов) с помощью промежуточного ПО функций и чата для точного управления поведением агента.
- **Создание контрольных точек рабочего процесса**: Используйте события рабочего процесса и сериализацию, чтобы сохранять и возобновлять длительные процессы агента.
- **Динамический выбор инструментов**: Сочетайте RAG по описаниям инструментов с регистрацией инструментов в MAF, чтобы для каждого запроса предлагать только подходящие инструменты.
- **Передача задач между агентами**: Используйте связи рабочего процесса и условную маршрутизацию для передачи задач между специализированными агентами.

## Размещение агентов LangChain / и LangGraph в Microsoft Foundry

Microsoft Agent Framework — это **совместимый с другими фреймворками** — вы не ограничены агентами, написанными с помощью MAF. Если у вас уже есть агент, созданный с помощью **LangChain** или **LangGraph**, вы можете запустить его как **размещённый агент Microsoft Foundry** и поручить Foundry управление средой выполнения, сеансами, масштабированием, удостоверением и конечными точками протоколов, сохранив логику агента в LangGraph.

Для этого используется пакет `langchain_azure_ai.agents.hosting` , который предоставляет скомпилированный граф LangGraph через те же протоколы, что и размещённые агенты Foundry.

**1. Установите дополнение для размещения:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Дополнение `hosting` устанавливает библиотеки протоколов Foundry: `azure-ai-agentserver-responses` (совместимую с OpenAI конечную точку `/responses` конечную точку) и `azure-ai-agentserver-invocations` (универсальную `/invocations` конечную точку).

**2. Выберите протокол размещения:**

| Протокол | Класс размещения | Конечная точка | Используйте, если |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | нужны совместимые с OpenAI чат, потоковая передача, история ответов и объединение сообщений в диалоги — рекомендуемый вариант по умолчанию для разговорных агентов. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | нужна пользовательская структура JSON, конечная точка в стиле веб-перехватчика или обработка, не связанная с диалогами. |

Поскольку **Responses API — основной API для разработки агентов в Foundry**, для большинства агентов начните с `ResponsesHostServer` .

**3. Настройте переменные среды** (`az login` сначала, чтобы `DefaultAzureCredential` мог проходить аутентификацию):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когда агент будет запущен в Foundry как размещённый агент, платформа автоматически добавит `FOUNDRY_PROJECT_ENDPOINT` .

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

Запустите его локально с помощью `python main.py`, а затем отправьте запрос Responses на адрес `http://localhost:8088/responses`.

**Основные особенности:**

- **Диалоги**: Клиенты продолжают диалог, передавая `previous_response_id` или `conversation` ID. Если граф скомпилирован с контрольной точкой LangGraph, Foundry связывает состояние диалога с контрольной точкой (в рабочей среде используйте надёжный механизм контрольных точек; `MemorySaver` подходит для локального тестирования).
- **Участие человека в цикле**: Если в графе используется `interrupt()`, `ResponsesHostServer` LangGraph, незавершённое прерывание представляется как элемент Responses `function_call` / `mcp_approval_request` , а клиенты возобновляют работу, передавая соответствующий элемент `function_call_output` / `mcp_approval_response`.
- **Развёртывание в Foundry**: Этот локальный `ResponsesHostServer` пример сам по себе не является шаблоном развёртывания в Foundry. Для настоящего развёртывания следуйте актуальному [краткому руководству по размещённым агентам](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), выберите путь LangChain/LangGraph и используйте поддерживаемый [пример размещённого агента Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Для развёртывания требуются роль **Foundry Project Manager** и дополнительные предварительные условия проекта; изучите шаблон до подготовки ресурсов.

Рабочая локальная версия этого примера находится в [примерах кода/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Полное руководство по размещению LangGraph, включая протокол Invocations, пользовательские схемы запросов и устранение неполадок, см. в разделе [Размещение агентов LangGraph в качестве размещённых агентов Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примеры кода 

Примеры кода для Microsoft Agent Framework находятся в этом репозитории в каталоге `xx-python-agent-framework` и в `xx-dotnet-agent-framework` файлах.

## Остались вопросы о Microsoft Agent Framework?

Присоединяйтесь к сообществу [Microsoft Foundry в Discord](https://discord.com/invite/ATgtXmAS5D) , чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.
## Предыдущий урок

[Память ИИ-агентов](../13-agent-memory/README.md)

## Следующий урок

[Создание агентов для работы с компьютером (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->