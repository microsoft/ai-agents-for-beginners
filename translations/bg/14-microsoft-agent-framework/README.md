# Запознаване с Microsoft Agent Framework

![Agent Framework](../../../translated_images/bg/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Въведение

В този урок ще разгледаме:

- Разбиране на Microsoft Agent Framework: основни функции и стойност  
- Разглеждане на ключовите понятия в Microsoft Agent Framework
- Разширени модели на MAF: работни потоци, междинен софтуер и памет

## Цели на обучението

След като завършите този урок, ще знаете как да:

- Създавате готови за производствена среда AI агенти с Microsoft Agent Framework
- Прилагате основните функции на Microsoft Agent Framework към вашите агентни случаи на употреба
- Използвате разширени модели, включително работни потоци, междинен софтуер и наблюдаемост

## Примерен код 

Примерен код за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можете да намерите в това хранилище във файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Разбиране на Microsoft Agent Framework

![Въведение във Framework](../../../translated_images/bg/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) е унифицираната рамка на Microsoft за създаване на AI агенти. Тя предлага гъвкавост за справяне с голямото разнообразие от агентни случаи на употреба в производствена и изследователска среда, включително:

- **Оркестриране на последователни агенти** в сценарии, в които са необходими поетапни работни потоци.
- **Паралелно оркестриране** в сценарии, в които агентите трябва да изпълняват задачи едновременно.
- **Оркестриране чрез групов чат** в сценарии, в които агентите могат да си сътрудничат по една задача.
- **Оркестриране чрез предаване** в сценарии, в които агентите си предават задачата един на друг при завършване на подзадачите.
- **Магнитно оркестриране** в сценарии, в които агент-мениджър създава и променя списък със задачи и координира подагентите, за да изпълнят задачата.

За да предоставя AI агенти в производствена среда, MAF включва и функции за:

- **Наблюдаемост** чрез използване на OpenTelemetry, където всяко действие на AI агента, включително извикването на инструменти, стъпките на оркестриране и потоците на разсъждение, както и наблюдението на производителността, се проследяват чрез таблата на Microsoft Foundry.
- **Сигурност** чрез естествено хостване на агентите в Microsoft Foundry, което включва контроли за сигурност като достъп, базиран на роли, обработка на лични данни и вградена безопасност на съдържанието.
- **Устойчивост** — нишките и работните потоци на агентите могат да бъдат спрени, подновени и възстановени след грешки, което позволява изпълнението на по-продължителни процеси.
- **Контрол** — поддържат се работни потоци с участие на човек, в които задачите се маркират като изискващи човешко одобрение.

Microsoft Agent Framework също така е създаден с фокус върху оперативната съвместимост:

- **Независимост от облачната платформа** — агентите могат да работят в контейнери, локално и в множество различни облаци.
- **Независимост от доставчика** — агентите могат да бъдат създавани чрез предпочитания от вас SDK, включително Azure OpenAI и OpenAI
- **Интегриране на отворени стандарти** — агентите могат да използват протоколи като Agent-to-Agent(A2A) и Model Context Protocol (MCP), за да откриват и използват други агенти и инструменти.
- **Добавки и конектори** — могат да се създават връзки към услуги за данни и памет като Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Нека видим как тези функции се прилагат към някои от основните понятия в Microsoft Agent Framework.

Изпълнявайте кода си с Microsoft Agent Framework локално, разположете го в Microsoft Foundry като хостван агент или го свържете с агент с подкана във Foundry. Използването на агент с подкана означава, че Foundry изпълнява оркестрирането на този агент; разполагането на хостван агент означава, че вашият код отговаря за оркестрирането, а Foundry управлява хостването. Прегледайте [Кратък преглед на типовете агенти на Microsoft в урок 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), за да разграничите избора си на рамка от избора на среда за изпълнение и хостване.

## Ключови понятия в Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/bg/agent-components.410a06daf87b4fef.webp)

**Създаване на агенти**

Създаването на агент включва дефиниране на услугата за извеждане (доставчика на LLM),
набор от инструкции, които AI агентът трябва да следва, и зададено `name`.
Инсталирайте зависимостите за курса и конфигурирайте проекта си в Microsoft Foundry
съгласно [ръководството за настройка на курса](../00-course-setup/README.md), преди да изпълните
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

За самостоятелна крайна точка на Azure OpenAI вижте [примера за Azure OpenAI в урок 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ако използвате и OpenAI, задайте `OPENAI_API_KEY` във вашата среда. `OpenAIChatClient`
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

За крайна точка, съвместима с OpenAI Chat Completions, посочете нейния базов URL адрес и модел.
Този пример с [MiniMax](https://platform.minimaxi.com/) изисква и `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За отдалечени агенти, използващи протокола A2A, вижте [примера за A2A в урок 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Изпълнение на агенти**

Използвайте `agent.run()` за пълен отговор. За да получавате актуализациите при пристигането им,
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

Всяко изпълнение на агент може да има и опции за персонализиране на параметри, като например `max_tokens`, използван от агента, `tools`, който агентът може да извиква, и дори самия `model`, използван за агента.

Това е полезно в случаите, когато за изпълнението на задачата на потребителя са необходими конкретни модели или инструменти.

**Инструменти**

Инструментите могат да се дефинират както при дефинирането на агента:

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

така и при изпълнението на агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сесии на агента**

Използвайте `agent.create_session()` и предавайте същата сесия на всяко изпълнение, за да запазите
състоянието на разговора между отделните обмени. Изпълнение без сесия не споделя контекст
със следващо изпълнение.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

След това можете да сериализирате сесията, за да я запазите за бъдеща употреба:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Междинен софтуер за агенти**

Агентите взаимодействат с инструменти и LLM, за да изпълняват задачите на потребителите. В определени сценарии искаме да изпълняваме действия или да ги проследяваме между тези взаимодействия. Междинният софтуер за агенти ни позволява да го правим чрез:

*Междинен софтуер за функции*

Този междинен софтуер ни позволява да изпълним действие между агента и функцията/инструмента, който той ще извика. Пример за употреба е, когато искате да регистрирате извикването на функцията.

В кода по-долу `next` определя дали да бъде извикан следващият междинен софтуер или самата функция.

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

*Междинен софтуер за чат*

Този междинен софтуер ни позволява да изпълним или регистрираме действие между агента и заявките към LLM.

Той съдържа важна информация, като например `messages`, които се изпращат към AI услугата.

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

Както разгледахме в урока `Agentic Memory`, паметта е важен елемент, който позволява на агента да работи в различни контексти. MAF предлага няколко различни типа памет:

*Памет в оперативната памет*

Това е паметта, съхранявана в сесиите по време на изпълнението на приложението.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Постоянни съобщения*

Тази памет се използва за съхраняване на историята на разговора между различни сесии. Тя се дефинира чрез `chat_message_store_factory` :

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

Тази памет се добавя към контекста преди изпълнението на агентите. Тя може да се съхранява във външни услуги като mem0:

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

**Наблюдаемост на агентите**

Наблюдаемостта е важна за създаването на надеждни и поддържаеми агентни системи. MAF се интегрира с OpenTelemetry, за да осигури проследяване и измервания за по-добра наблюдаемост.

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

MAF предлага предварително дефинирани стъпки за изпълнение на задача, наречени работни потоци, които включват AI агенти като компоненти в тези стъпки.

Работните потоци се състоят от различни компоненти, които позволяват по-добър контрол върху потока на изпълнение. Те също така поддържат **оркестриране на множество агенти** и **контролни точки** за запазване на състоянието на работния поток.

Основните компоненти на работния поток са:

**Изпълнители**

Изпълнителите получават входни съобщения, изпълняват зададените им задачи и след това генерират изходно съобщение. Така работният поток напредва към изпълнението на по-голямата задача. Изпълнителите могат да бъдат AI агент или потребителска логика.

**Ребра**

Ребрата се използват за дефиниране на потока от съобщения в работния поток. Те могат да бъдат:

*Директни ребра* - Обикновени връзки едно към едно между изпълнители:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условни ребра* - Активират се след изпълнение на определено условие. Например, когато няма свободни хотелски стаи, изпълнителят може да предложи други възможности.

*Ребра тип switch-case* - Насочват съобщенията към различни изпълнители въз основа на зададени условия. Например, ако клиентът, пътуващ, има приоритетен достъп, задачите му ще бъдат обработени чрез друг работен поток.

*Разклоняващи се ребра* - Изпращат едно съобщение до множество цели.

*Събиращи ребра* - Събират множество съобщения от различни изпълнители и ги изпращат към една цел.

**Събития**

За по-добра наблюдаемост на работните потоци MAF предлага вградени събития за изпълнение, включително:

- `WorkflowStartedEvent`  - Изпълнението на работния поток започва
- `WorkflowOutputEvent` - Работният поток генерира изход
- `WorkflowErrorEvent` - В работния поток възниква грешка
- `ExecutorInvokeEvent`  - Изпълнителят започва обработка
- `ExecutorCompleteEvent`  -  Изпълнителят приключва обработката
- `RequestInfoEvent` - Изпраща се заявка

## Разширени модели на MAF

Горните раздели разглеждат ключовите понятия в Microsoft Agent Framework. Когато създавате по-сложни агенти, обърнете внимание на следните разширени модели:

- **Композиция на междинен софтуер**: Свържете множество обработчици на междинен софтуер (регистриране, удостоверяване, ограничаване на честотата), като използвате междинен софтуер за функции и чат, за да контролирате поведението на агента с по-голяма прецизност.
- **Контролни точки в работния поток**: Използвайте събитията и сериализацията на работния поток, за да запазвате и подновявате продължителни процеси на агенти.
- **Динамичен избор на инструменти**: Комбинирайте RAG върху описанията на инструментите с регистрацията на инструменти в MAF, за да предоставяте само подходящите инструменти за всяка заявка.
- **Предаване между множество агенти**: Използвайте ребрата на работния поток и условното маршрутизиране, за да оркестрирате предаването на задачи между специализирани агенти.

## Хостване на агенти LangChain / LangGraph в Microsoft Foundry

Microsoft Agent Framework е **съвместима с други рамки** — не сте ограничени до агенти, написани с MAF. Ако вече имате агент, създаден с **LangChain** или **LangGraph**, можете да го изпълнявате като **хостван агент в Microsoft Foundry**, така че Foundry да управлява средата за изпълнение, сесиите, мащабирането, идентичността и крайните точки на протокола вместо вас, докато логиката на агента ви остава в LangGraph.

Това се осъществява чрез пакета `langchain_azure_ai.agents.hosting`, който предоставя компилиран граф LangGraph чрез същите протоколи, използвани от хостваните агенти във Foundry.

**1. Инсталирайте добавката за хостване:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Добавката `hosting` инсталира библиотеките за протоколи на Foundry: `azure-ai-agentserver-responses` (съвместимата с OpenAI крайна точка `/responses`) и `azure-ai-agentserver-invocations` (общата крайна точка `/invocations`).

**2. Изберете протокол за хостване:**

| Протокол | Клас за хостване | Крайна точка | Използвайте, когато |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Желаете чат, съвместим с OpenAI, поточно предаване, история на отговорите и нишки на разговорите — препоръчителната настройка по подразбиране за агенти за разговори. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Нуждаете се от персонализирана JSON структура, крайна точка в стил webhook или обработка, която не е разговорна. |

Тъй като **Responses API е основният API за разработване на агенти във Foundry**, за повечето агенти започнете с `ResponsesHostServer`.

**3. Конфигурирайте променливите на средата** (`az login` първо, за да може `DefaultAzureCredential` да се удостоверява):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когато агентът по-късно се изпълнява като хостван агент във Foundry, платформата автоматично задава `FOUNDRY_PROJECT_ENDPOINT`.

**4. Предоставете агент LangGraph чрез протокола Responses:**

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

Изпълнете го локално с `python main.py`, след което изпратете заявка Responses към `http://localhost:8088/responses`.

**Основни характеристики:**

- **Разговори**: Клиентите продължават разговор, като предават `previous_response_id` или идентификатор `conversation`. Ако графът ви е компилиран с контролна точка LangGraph, Foundry свързва състоянието на разговора с контролната точка (използвайте постоянна контролна точка в производствена среда; `MemorySaver` е подходяща за локално тестване).
- **Участие на човек**: Ако графът ви използва LangGraph `interrupt()`, `ResponsesHostServer` показва чакащото прекъсване като елемент Responses `function_call` / `mcp_approval_request`, а клиентите подновяват изпълнението със съответстващ `function_call_output` / `mcp_approval_response`.
- **Разполагане във Foundry**: Този локален пример `ResponsesHostServer` сам по себе си не е шаблон за разполагане във Foundry. За реално разполагане следвайте актуалното [ръководство за бърз старт за хоствани агенти](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), изберете пътя за LangChain/LangGraph и използвайте поддържания [пример за хостван агент във Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). За разполагането са необходими ролята **Foundry Project Manager** и допълнителни предварителни изисквания за проекта; прегледайте шаблона, преди да предоставяте ресурси.

Изпълнима локална версия на този пример се намира в [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За пълното ръководство за хостване на LangGraph, включително протокола Invocations, персонализираните схеми на заявките и отстраняването на проблеми, вижте [Хостване на агенти LangGraph като хоствани агенти във Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примерен код 

Примерен код за Microsoft Agent Framework можете да намерите в това хранилище във файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Имате още въпроси за Microsoft Agent Framework?

Присъединете се към [Discord сървъра на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), за да се запознаете с други обучаващи се, да присъствате на консултационни часове и да получите отговори на въпросите си за AI агентите.
## Предишен урок

[Памет за AI агенти](../13-agent-memory/README.md)

## Следващ урок

[Изграждане на агенти за работа с компютър (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->