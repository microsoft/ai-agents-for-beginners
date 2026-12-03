# Изследване на Microsoft Agent Framework

![Agent Framework](../../../translated_images/bg/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Въведение

Този урок ще обхване:

- Разбиране на Microsoft Agent Framework: ключови функции и стойност  
- Изследване на ключовите концепции на Microsoft Agent Framework
- Разширени модели на MAF: работни потоци, междинен софтуер и памет

## Цели на обучението

След завършване на този урок, ще знаете как да:

- Създавате готови за продукция AI агенти с помощта на Microsoft Agent Framework
- Прилагате основните функции на Microsoft Agent Framework във вашите агентски случаи на употреба
- Използвате усъвършенствани модели, включително работни потоци, междинен софтуер и наблюдаемост

## Примери с код 

Примерите с код за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) могат да бъдат намерени в този репозиторий под файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Разбиране на Microsoft Agent Framework

![Framework Intro](../../../translated_images/bg/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) е единната рамка на Microsoft за изграждане на AI агенти. Тя предлага гъвкавост за адресиране на широкото разнообразие от агентски случаи на употреба, наблюдавани както в продукционни, така и в изследователски среди, включително:

- **Последователна оркестрация на агенти** в сценарии, в които са необходими стъпка по стъпка работни потоци.
- **Паралелна оркестрация** в сценарии, в които агенти трябва да изпълнят задачи едновременно.
- **Оркестрация на групов чат** в сценарии, в които агенти могат да си сътрудничат по една задача.
- **Оркестрация на предаване** в сценарии, в които агенти предават задачата един на друг, докато подзадачите се изпълняват.
- **Магнитна оркестрация** в сценарии, в които агент мениджър създава и модифицира списък със задачи и координира подагенти за изпълнение на задачата.

За доставяне на AI агенти в производството, MAF включва и функции за:

- **Наблюдаемост** чрез използването на OpenTelemetry, където всяко действие на AI агента, включително извикване на инструменти, етапи на оркестрация, логически потоци и мониторинг на производителността през таблата на Microsoft Foundry.
- **Сигурност** чрез хостване на агенти нативно в Microsoft Foundry, което включва контрол на достъпа на база роли, обработка на лични данни и вградена безопасност на съдържанието.
- **Трайност** тъй като нишките и работните потоци на агенти могат да се паузират, възобновяват и възстановяват от грешки, което позволява по-дълги процеси.
- **Контрол** тъй като работни потоци с човек в цикъла са поддържани, където задачите се маркират като изискващи човешко одобрение.

Microsoft Agent Framework също се фокусира върху интероперабилността чрез:

- **Бъде облачно-агностичен** - агентите могат да работят в контейнери, на място и в различни облаци.
- **Бъде доставчик-агностичен** - агентите могат да бъдат създавани чрез предпочитаното SDK, включително Azure OpenAI и OpenAI
- **Интегриране на отворени стандарти** - агентите могат да използват протоколи като Agent-to-Agent (A2A) и Model Context Protocol (MCP) за откриване и използване на други агенти и инструменти.
- **Плъгини и конектори** - връзки могат да бъдат установени към данни и услуги за памет като Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Нека разгледаме как тези функции се прилагат към някои от основните концепции на Microsoft Agent Framework.

Стартирайте своя Microsoft Agent Framework код локално, разположете го в Microsoft Foundry като хостван агент или го свържете с агент с подканващ интерфейс в Foundry. Използването на агент с подканващ интерфейс означава, че Foundry управлява оркестрацията на този агент; разполагането на хостван агент означава, че вашият код управлява оркестрацията, докато Foundry се грижи за хостинга. Прегледайте [Типовете Microsoft агенти накратко в урок 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), за да разграничите избора на рамка от избора на време за изпълнение и хостинг.

## Ключови концепции на Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/bg/agent-components.410a06daf87b4fef.webp)

**Създаване на агенти**

Създаването на агент става чрез определяне на услуга за извеждане на изводи (LLM доставчик), 
набор от инструкции, които AI агентът да следва, и зададен `name`.
Инсталирайте зависимостите на курса и конфигурирайте вашия Microsoft Foundry проект 
с помощта на [руководството за настройка на курса](../00-course-setup/README.md), преди да стартирате
тези примери.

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

За самостоятелна крайна точка на Azure OpenAI вижте [пример за урок 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ако използвате и OpenAI, задайте `OPENAI_API_KEY` в средата си. `OpenAIChatClient`
използва Responses API, а `OpenAIChatCompletionClient` използва Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

За съвместима с OpenAI крайна точка за Chat Completions, посочете нейната базова URL и модел.
Този [MiniMax](https://platform.minimaxi.com/) пример също изисква `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За отдалечени агенти, използващи протокола A2A, вижте [пример за урок 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Стартиране на агенти**

Използвайте `agent.run()` за пълен отговор. За да получавате актуализации, докато пристигат,
итерирайте през `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Всеки изпълнен агент може също да има опции за настройка на параметри като `max_tokens`, използвани от агента, `tools`, който агентът може да извиква, и дори самия `model`, използван за агента.

Това е полезно в случаи, когато са необходими специфични модели или инструменти за изпълнение на задачата на потребителя.

**Инструменти**

Инструментите могат да бъдат дефинирани както при дефиниране на агента:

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

така и при стартиране на агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сесии на агенти**

Използвайте `agent.create_session()` и предавайте същата сесия при всяко изпълнение, за да запазите
състоянието на разговора между ходовете. Изпълнение без сесия не споделя контекст
с по-късно изпълнение.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

След това можете да сериализирате сесията, за да я съхраните за по-късна употреба:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Междинен слой на агента (Middleware)**

Агентите взаимодействат с инструменти и LLM, за да изпълнят задачите на потребителя. В определени сценарии искаме да изпълним или проследим действия между тези взаимодействия. Междинният слой на агента ни позволява да направим това чрез:

*Middleware за функции*

Този middleware ни позволява да изпълним действие между агента и една функция/инструмент, който той ще извика. Пример, когато това би се използвало, е ако искате да направите запис на извикването на функцията.

В долния код `next` определя дали трябва да се извика следващият middleware или действителната функция.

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

*Middleware за чат*

Този middleware ни позволява да изпълним или регистрираме действие между агента и заявките към LLM.

Това съдържа важна информация, като `messages`, които се изпращат към AI услугата.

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

**Памет на агента**

Както беше разгледано в `Agentic Memory` урока, паметта е важна съставка, която позволява на агента да оперира в различни контексти. MAF предлага няколко различни вида памет:

*Памет в рамките на сесията (In-Memory Storage)*

Това е паметта, съхранявана в сесиите по време на изпълнение на приложението.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Постоянни съобщения*

Тази памет се използва при съхраняване на история на разговора през различни сесии. Тя се дефинира чрез `chat_message_store_factory`:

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

*Динамична памет*

Тази памет се добавя към контекста преди да стартират агенти. Тези памети могат да се съхраняват във външни услуги като mem0:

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

**Наблюдаемост на агента**

Наблюдаемостта е важна за изграждането на надеждни и поддържими агентни системи. MAF се интегрира с OpenTelemetry, за да предостави трасиране и метри за по-добра наблюдаемост.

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

### Работни потоци

MAF предлага работни потоци, които са предварително дефинирани стъпки за изпълнение на задача и включват AI агенти като компоненти в тези стъпки.

Работните потоци се състоят от различни компоненти, които позволяват по-добър контрол на потока. Работните потоци също така позволяват **орекстрация с множество агенти** и **поставяне на точка на проверка** за запазване на състоянията на работния поток.

Основните компоненти на работния поток са:

**Изпълнители (Executors)**

Изпълнителите получават входящи съобщения, изпълняват възложените им задачи и след това произвеждат изходящо съобщение. Това задвижва работния поток напред към завършване на по-голямата задача. Изпълнителите могат да бъдат AI агенти или персонализирана логика.

**Ръбове (Edges)**

Ръбовете се използват за дефиниране на потока на съобщенията в работния поток. Те могат да бъдат:

*Директни ръбове* - Прости връзки един към един между изпълнителите:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условни ръбове* - Активират се след изпълнение на определено условие. Например, когато хотелските стаи са изчерпани, изпълнителят може да предложи други опции.

*Ръбове тип превключвател* - Изпращат съобщения към различни изпълнители въз основа на определени условия. Например, ако клиент за пътуване има приоритетен достъп и задачите му ще бъдат обработени през друг работен поток.

*Ръбове fan-out* - Изпращат едно съобщение до множество цели.

*Ръбове fan-in* - Събират множество съобщения от различни изпълнители и ги изпращат до една цел.

**Събития**

За да предостави по-добра наблюдаемост на работните потоци, MAF предлага вградени събития за изпълнението, включително:

- `WorkflowStartedEvent`  - Започване на изпълнение на работния поток
- `WorkflowOutputEvent` - Работният поток произвежда изход
- `WorkflowErrorEvent` - Работният поток среща грешка
- `ExecutorInvokeEvent`  - Изпълнителят започва обработка
- `ExecutorCompleteEvent`  - Изпълнителят завършва обработка
- `RequestInfoEvent` - Изпраща се заявка

## Разширени модели на MAF

Горните раздели разглеждат ключовите концепции на Microsoft Agent Framework. Когато изграждате по-сложни агенти, ето някои разширени модели, които да обмислите:

- **Композиция на middleware**: Свържете няколко средни слоя (логиране, удостоверяване, ограничаване на скоростта) с помощта на middleware за функции и чат за прецизен контрол над поведението на агента.
- **Поставяне на точки на проверка в работния поток**: Използвайте събитията на работния поток и сериализация за запазване и възобновяване на дългосрочни процеси на агента.
- **Динамичен избор на инструменти**: Комбинирайте RAG върху описания на инструменти с регистрацията на инструменти в MAF, за да представите само релевантните инструменти за всяко запитване.
- **Прехвърляне между множество агенти**: Използвайте ръбовете и условното насочване на работния поток за оркестрация на прехвърляния между специализирани агенти.

## Хостване на LangChain / LangGraph агенти в Microsoft Foundry

Microsoft Agent Framework е **съвместим с различни рамки** — не сте ограничени до агенти, написани с MAF. Ако вече имате агент, изграден с **LangChain** или **LangGraph**, можете да го стартирате като **агент, хостван в Microsoft Foundry**, така че Foundry да управлява изпълнението, сесиите, мащабирането, идентичността и протоколните крайни точки за вас, докато логиката на агента остава в LangGraph.

Това се осъществява с пакета `langchain_azure_ai.agents.hosting`, който излага компилирана LangGraph графика чрез същите протоколи, използвани от агенти, хоствани в Foundry.

**1. Инсталирайте хостинг допълнението:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Допълнението `hosting` инсталира Foundry протоколните библиотеки: `azure-ai-agentserver-responses` (OpenAI-съвместима крайна точка `/responses`) и `azure-ai-agentserver-invocations` (обща крайна точка `/invocations`).

**2. Изберете хостинг протокол:**

| Протокол | Клас на хоста | Крайна точка | Използвайте, когато |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Искате chat, стрийминг, история на отговорите и нишки в разговора, съвместими с OpenAI — препоръчителният по подразбиране за разговорни агенти. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Нуждаете се от персонализирана JSON форма, webhook-стил крайна точка или неразговорна обработка. |

Тъй като **Responses API е основният API за разработване на агенти в Foundry**, започнете с `ResponsesHostServer` за повечето агенти.

**3. Конфигурирайте променливите на средата** (`az login` първо, за да може `DefaultAzureCredential` да се удостоверява):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когато агентът по-късно работи като хостван агент в Foundry, платформата автоматично инжектира `FOUNDRY_PROJECT_ENDPOINT`.

**4. Изложете LangGraph агент чрез протокола Responses:**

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

Стартирайте го локално с `python main.py`, след което изпратете Responses заявка до `http://localhost:8088/responses`.

**Ключови поведения:**

- **Разговори**: Клиентите продължават разговор, като подават `previous_response_id` или `conversation` ID. Ако графиката ви е компилирана с LangGraph точка на проверка, Foundry свързва състоянието на разговора с точката на проверка (използвайте издръжлива точка на проверка в продукция; `MemorySaver` е подходяща за локално тестване).
- **Човек в цикъла**: Ако графиката ви използва LangGraph `interrupt()`, `ResponsesHostServer` показва чакащата прекъсваща команда като Responses `function_call` / `mcp_approval_request` артикул, а клиентите продължават с подходящ `function_call_output` / `mcp_approval_response`.
- **Деплой в Foundry**: Използвайте Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (локално, изисква Docker), след това `azd provision` и `azd deploy`. Деплоймент на хостван агент изисква ролята **Foundry Project Manager**.

Изпълнима версия на този пример е в [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За пълно ръководство (протокол Invocations, персонализирани заявки и отстраняване на проблеми) вижте [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примери за код

Примери с код за Microsoft Agent Framework могат да бъдат намерени в този репозиториум в файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Имаш ли още въпроси за Microsoft Agent Framework?

Присъедини се към [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), за да се срещнеш с други учащи, да посетиш часове за въпроси и отговори и да получиш отговори на твоите въпроси за AI агентите.
## Предишен урок

[Памет за AI агенти](../13-agent-memory/README.md)

## Следващ урок

[Създаване на агенти за използване на компютър (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->