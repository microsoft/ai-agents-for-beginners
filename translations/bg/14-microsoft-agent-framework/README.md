# Запознаване с Microsoft Agent Framework

![Agent Framework](../../../translated_images/bg/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Въведение

В този урок ще разгледаме:

- Microsoft Agent Framework: основни функции и предимства  
- Основни концепции на Microsoft Agent Framework
- Разширени модели на MAF: работни потоци, междинен софтуер и памет

## Цели на обучението

След като завършите този урок, ще знаете как да:

- Изграждате готови за продукционна среда AI агенти с Microsoft Agent Framework
- Прилагате основните функции на Microsoft Agent Framework към своите агентни случаи на употреба
- Използвате разширени модели, включително работни потоци, междинен софтуер и наблюдаемост

## Примерен код 

Примерен код за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можете да намерите в това хранилище във файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework` .

## Microsoft Agent Framework: основни концепции

![Въведение в Agent Framework](../../../translated_images/bg/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) е унифицираната рамка на Microsoft за изграждане на AI агенти. Тя предлага гъвкавост за широк набор от агентни случаи на употреба в продукционна среда и научноизследователски среди, включително:

- **Оркестрация на агенти последователно** в ситуации, изискващи работни потоци стъпка по стъпка.
- **Паралелна оркестрация** в ситуации, когато агентите трябва да изпълняват задачи едновременно.
- **Оркестрация чрез групов чат** в ситуации, когато агентите могат да си сътрудничат по една задача.
- **Оркестрация с предаване на задачи** в ситуации, когато агентите си предават задачата, след като подзадачите бъдат изпълнени.
- **Магнитна оркестрация** в ситуации, когато агент мениджър създава и променя списък със задачи и координира подагентите при изпълнението им.

За да осигури продукционна среда за AI агенти, MAF включва и функции за:

- **Наблюдаемост** чрез OpenTelemetry, което позволява да се проследяват всяко действие на AI агента, включително извикванията на инструменти, стъпките на оркестрация и потоците на разсъждение, както и да се наблюдава производителността чрез таблата на Microsoft Foundry.
- **Сигурност** чрез нативно хостване на агентите в Microsoft Foundry, което включва механизми за сигурност като ролеви достъп, обработка на лични данни и вградена безопасност на съдържанието.
- **Устойчивост** тъй като нишките и работните потоци на агентите могат да се поставят на пауза, да се възобновяват и да се възстановяват след грешки, което позволява по-продължителни процеси.
- **Контрол** тъй като се поддържат работни потоци с участието на човек, при които задачите се маркират като изискващи човешко одобрение.

Microsoft Agent Framework се стреми и към оперативна съвместимост чрез:

- **Независимост от облачната платформа** - Агентите могат да работят в контейнери, локално и в различни облачни среди.
- **Независимост от доставчика** - Агентите могат да се създават чрез предпочитания от вас SDK, включително Azure OpenAI и OpenAI
- **Интегриране на отворени стандарти** - Агентите могат да използват протоколи като Agent-to-Agent(A2A) и Model Context Protocol (MCP) за откриване и използване на други агенти и инструменти.
- **Приставки и конектори** - Могат да се създават връзки към услуги за данни и памет, като Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Нека разгледаме как тези функции се прилагат към някои от основните концепции на Microsoft Agent Framework.

Изпълнявайте кода си с Microsoft Agent Framework локално, разположете го в Microsoft Foundry като хостван агент или се свържете с агент с подсказка във Foundry. При агент с подсказка оркестрацията се изпълнява от Foundry; при разполагане на хостван агент оркестрацията се контролира от вашия код, а Foundry управлява хостването. Прегледайте [Преглед на типовете агенти на Microsoft в урок 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) за да разграничите избора на рамка от избора на среда за изпълнение и хостване.

## Основни концепции на Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/bg/agent-components.410a06daf87b4fef.webp)

**Създаване на агенти**

Агентите се създават чрез дефиниране на услугата за извод (доставчик на LLM), набор от
инструкции, които AI агентът трябва да следва, и присвоен `name`.
Инсталирайте зависимостите за курса и конфигурирайте проекта си в Microsoft Foundry
чрез [ръководството за настройка на курса](../00-course-setup/README.md) преди да стартирате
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

За самостоятелна крайна точка на Azure OpenAI вижте [пример за Azure OpenAI от урок 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework включва и два клиента на OpenAI. Разликата между тях е в това кой
API извикват:

• **`OpenAIChatClient`**: Използва Responses API — по-новия API, който курсът използва за агенти и инструменти.

• **`OpenAIChatCompletionClient`**: Използва Chat Completions API — по-стария API в стил „изпрати съобщения, получи съобщение“, който все още се използва от много съществуващи приложения.

В този курс и двата клиента се свързват с внедрен модел в Microsoft Foundry. Подайте им
стойностите `azure_endpoint` и `credential`, като използвате `AZURE_OPENAI_ENDPOINT` и
`AZURE_OPENAI_DEPLOYMENT` от [ръководството за настройка на курса](../00-course-setup/README.md):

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

Ако не сте сигурни кой да изберете, изберете `OpenAIChatClient`. Стойността `model` е
името на внедрения ви модел във Foundry, така че следва графика за извеждане от употреба на модели на
[Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
вместо този на OpenAI.

За крайна точка Chat Completions, съвместима с OpenAI, задайте нейния базов URL адрес и модел.
В този [MiniMax](https://platform.minimaxi.com/) пример се изисква и `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За отдалечени агенти, използващи протокола A2A, вижте [пример за A2A от урок 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Изпълнение на агенти**

Използвайте `agent.run()` за пълен отговор. За да получавате актуализациите при пристигането им,
обхождайте с итерация `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Всяко изпълнение на агент може да има и опции за персонализиране на параметри, като `max_tokens` използвания от агента модел, `tools` инструментите, които агентът може да извиква, и дори самия `model` агент

Това е полезно в ситуации, когато за изпълнението на задача на потребител са необходими конкретни модели или инструменти.

**Инструменти**

Инструментите могат да се дефинират при създаването на агента:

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

както и при изпълнението му:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сесии на агенти**

Използвайте `agent.create_session()` и подавайте една и съща сесия при всяко изпълнение, за да запазите
състоянието на разговора между ходовете. Изпълнение без сесия не споделя контекста
със следващо изпълнение.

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

**Междинен софтуер за агенти**

Агентите взаимодействат с инструменти и LLM, за да изпълняват задачите на потребителите. В някои ситуации искаме да извършваме действия или да проследяваме взаимодействията между тях. Междинният софтуер за агенти ни позволява да го правим чрез:

*Междинен софтуер за функции*

Този междинен софтуер позволява да извършим действие между агента и функцията/на инструмент, който той ще извика. Например може да го използвате, когато искате да регистрирате извикването на функцията.

В кода по-долу `next` определя дали да се извика следващият междинен софтуер или самата функция.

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

Този междинен софтуер позволява да извършваме действия или да регистрираме заявките между агента и LLM.

Той съдържа важна информация, например `messages` съобщенията, които се изпращат до AI услугата.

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

**Памет на агентите**

В урока [Памет на агентите](../13-agent-memory/README.md)видяхте защо паметта е важна:
тя позволява на агента да помни какво сте му казали, така че да не се налага да го повтаряте.
Microsoft Agent Framework предоставя три основни градивни елемента за памет, като всеки от тях
надгражда предходния. Не е нужно да използвате и трите наведнъж. Започнете със сесиите и
добавете останалите, когато агентът ви има нужда от тях.

*Краткосрочна памет със сесии*

Една **сесия** съхранява историята на един разговор. Мислете за нея като за бележник, който агентът
води, докато разговаряте. Вече разгледахте сесиите в раздела „Сесии на агенти“ по-горе:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Не е необходимо да настройвате нищо допълнително. Agent Framework съхранява съобщенията в сесията вместо
вас, като използва вграден **доставчик на история** (— компонент, който зарежда и записва съобщения)
наречен `InMemoryHistoryProvider`. Този бележник се запазва само докато програмата ви работи.

*Запазване на разговор за по-късно*

За да продължите разговор след рестартиране на приложението, запазете сесията и я заредете отново.
`to_dict()` преобразува сесията, включително историята ѝ, в обикновени данни, които можете да съхраните като JSON:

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

Агентът може да отговори „Лисабон“, защото възстановената сесия все още съдържа предишните
съобщения. В истинско приложение обикновено бихте запазили по една сесия за всеки потребител в база данни,
а не в локален файл.

*Дългосрочна памет с доставчици на контекст*

Понякога агентът трябва да помни даден факт в рамките на *различни* разговори, например
любимото място на пътник. За това се грижи **доставчик на контекст** . Това е малък клас с
две куки, които Agent Framework извиква при всяко изпълнение:

• **`before_run`**: Извиква се преди моделът да бъде задействан. Използвайте го, за да добавите информация, която агентът трябва да помни, например „Този пътник предпочита място до прозореца“.

• **`after_run`**: Извиква се след отговора на модела. Използвайте го, за да откривате нови факти, които си струва да бъдат запазени.

Ето един малък доставчик, който запомня един вид предпочитание:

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

За да го използвате, подайте доставчика на `as_agent()` заедно със същия `client` който създадохте в
началото на този урок:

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

Второто изпълнение започва с нова сесия, така че не може да види първия разговор. Въпреки това
агентът все така препоръчва място до прозореца, защото `before_run` добави запазеното предпочитание
към инструкциите си. Сесиите продължават да работят както преди: Agent Framework автоматично добавя
вградения си доставчик на история, освен ако не зададете свой.

В този пример предпочитанията се съхраняват в паметта за всички потребители, което е подходящо за обучение.
В истинско приложение бихте ги запазвали в база данни за всеки потребител. Готовите услуги за памет се интегрират
по същия начин. Например незадължителният пакет `agent-framework-mem0` за (предварителна версия
към момента на писане) предоставя `Mem0ContextProvider`, който съхранява спомени в
[Mem0](../13-agent-memory/README.md#mem0).

**Наблюдаемост на агентите**

Наблюдаемостта е важна за изграждането на надеждни и лесни за поддръжка агентни системи. MAF се интегрира с OpenTelemetry, за да предостави проследявания и измервания за по-добра наблюдаемост.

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

MAF предлага работни потоци с предварително зададени стъпки за изпълнение на задача, в които AI агенти участват като компоненти.

Работните потоци се състоят от различни компоненти, които осигуряват по-добър контрол върху потока. Те позволяват и **оркестрация на множество агенти** и **създаване на контролни точки** за запазване на състоянията на работния поток.

Основните компоненти на работния поток са:

**Изпълнители**

Изпълнителите получават входни съобщения, изпълняват възложените им задачи и след това генерират изходно съобщение. Така работният поток напредва към изпълнението на цялостната задача. Изпълнителите могат да бъдат AI агенти или персонализирана логика.

**Ребра**

Ребрата определят потока на съобщенията в работния поток. Те могат да бъдат:

*Преки ребра* - Прости връзки едно към едно между изпълнители:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условни ребра* - Активират се при изпълнение на определено условие. Например, ако няма свободни хотелски стаи, изпълнителят може да предложи други варианти.

*Ребра тип switch-case* - Насочват съобщенията към различни изпълнители въз основа на зададени условия. Например, ако клиентът за пътуване има приоритетен достъп, задачите му ще бъдат обработвани чрез друг работен поток.

*Ребра тип fan-out* - Изпращат едно съобщение до множество получатели.

*Ребра тип fan-in* - Събират множество съобщения от различни изпълнители и ги изпращат до един получател.

**Събития**

За по-добра наблюдаемост на работните потоци MAF предоставя вградени събития за изпълнението, включително:

- `WorkflowStartedEvent`  - Започва изпълнението на работния поток
- `WorkflowOutputEvent` - Работният поток генерира изходни данни
- `WorkflowErrorEvent` - В работния поток възниква грешка
- `ExecutorInvokeEvent`  - Изпълнителят започва обработка
- `ExecutorCompleteEvent`  - Изпълнителят приключва обработката
- `RequestInfoEvent` - Изпраща се заявка

## Разширени модели на MAF

В разделите по-горе бяха разгледани основните концепции на Microsoft Agent Framework. Когато изграждате по-сложни агенти, обърнете внимание на следните разширени модели:

- **Комбиниране на междинен софтуер**: Свързвайте последователно множество обработчици на междинен софтуер (като регистриране, удостоверяване и ограничаване на честотата) чрез междинен софтуер за функции и чат, за да контролирате поведението на агента с висока прецизност.
- **Контролни точки в работните потоци**: Използвайте събитията и сериализацията на работния поток, за да запазвате и възобновявате продължителни процеси на агенти.
- **Динамичен избор на инструменти**: Комбинирайте RAG върху описанията на инструментите с регистрацията на инструменти в MAF, за да показвате само подходящите инструменти за всяка заявка.
- **Предаване на задачи между множество агенти**: Използвайте ребрата на работния поток и условното маршрутизиране, за да организирате предаването на задачи между специализирани агенти.

## Хостване на агенти LangChain / и LangGraph в Microsoft Foundry

Microsoft Agent Framework е **съвместима с различни framework-и** — не сте ограничени до агенти, създадени с MAF. Ако вече имате агент, изграден с **LangChain** или **LangGraph**, можете да го стартирате като **хостван агент в Microsoft Foundry** така че Foundry да управлява средата за изпълнение, сесиите, мащабирането, идентичността и крайните точки на протоколите вместо вас, докато логиката на агента ви остава в LangGraph.

Това става чрез `langchain_azure_ai.agents.hosting` пакета, който предоставя компилиран LangGraph граф чрез същите протоколи, използвани от хостваните агенти на Foundry.

**1. Инсталирайте добавката за хостване:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Добавката `hosting` инсталира библиотеките за протоколи на Foundry: `azure-ai-agentserver-responses` (съвместимата с OpenAI крайна точка `/responses` и) общата крайна точка `azure-ai-agentserver-invocations` (и `/invocations` общата крайна точка).

**2. Изберете протокол за хостване:**

| Протокол | Клас на хоста | Крайна точка | Използвайте, когато |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Искате съвместими с OpenAI чат, поточно предаване, история на отговорите и нишки на разговорите — препоръчителната настройка по подразбиране за разговорни агенти. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Имате нужда от персонализирана JSON структура, крайна точка в стил webhook или обработка, която не е разговорна. |

Тъй като **Responses API е основният API за разработване на агенти във Foundry**, започнете с `ResponsesHostServer` за повечето агенти.

**3. Конфигурирайте променливите на средата** (`az login` първо, за да може `DefaultAzureCredential` да се удостоверява):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когато по-късно агентът работи като хостван агент във Foundry, платформата автоматично задава `FOUNDRY_PROJECT_ENDPOINT` .

**4. Предоставете LangGraph агент чрез протокола Responses:**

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

Стартирайте го локално с `python main.py`, след което изпратете заявка Responses до `http://localhost:8088/responses`.

**Основни характеристики:**

- **Разговори**: Клиентите продължават разговора, като подават `previous_response_id` или `conversation` ID. Ако графът ви е компилиран с контролна точка на LangGraph, Foundry обвързва състоянието на разговора с контролната точка (използвайте устойчива контролна точка в продукционна среда; `MemorySaver` е подходяща за локално тестване).
- **Човек в цикъла**: Ако графът ви използва LangGraph `interrupt()`, `ResponsesHostServer` предоставя чакащото прекъсване като елемент Responses `function_call` / `mcp_approval_request` , а клиентите продължават с подходящ `function_call_output` / `mcp_approval_response`.
- **Разгръщане във Foundry**: Този локален `ResponsesHostServer` пример сам по себе си не е шаблон за разгръщане във Foundry. За реално разгръщане следвайте актуалното [ръководство за бърз старт за хоствани агенти](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), изберете пътя за LangChain/LangGraph и използвайте поддържания [пример за хостван агент във Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). За разгръщането са необходими ролята **Foundry Project Manager** и допълнителни предварителни изисквания за проекта; прегледайте шаблона, преди да осигурите ресурсите.

Версия на този пример, която може да се стартира локално, се намира в [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За пълното ръководство за хостване на LangGraph, включително протокола Invocations, персонализирани схеми на заявки и отстраняване на неизправности, вижте [Хостване на LangGraph агенти като хоствани агенти във Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примерен код 

Примери за код за Microsoft Agent Framework можете да намерите в това хранилище, в директорията `xx-python-agent-framework` и `xx-dotnet-agent-framework` файловете.

## Имате още въпроси за Microsoft Agent Framework?

Присъединете се към [Discord сървъра на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) за да се запознаете с други обучаващи се, да участвате в приемните часове и да получите отговори на въпросите си за AI агентите.
## Предишен урок

[Памет за AI агенти](../13-agent-memory/README.md)

## Следващ урок

[Създаване на агенти за управление на компютър (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->