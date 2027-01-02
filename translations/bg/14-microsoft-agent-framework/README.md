# Изследване на Microsoft Agent Framework

![Agent Framework](../../../translated_images/bg/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Въведение

В този урок ще разгледаме:

- Запознаване с Microsoft Agent Framework: ключови функции и стойност  
- Изследване на ключовите концепции на Microsoft Agent Framework
- Разширени модели в MAF: работни потоци, междинен софтуер и памет

## Цели на обучението

След като завършите този урок, ще знаете как да:

- Създавате готови за производствена употреба AI агенти с Microsoft Agent Framework
- Прилагате основните функции на Microsoft Agent Framework във вашите случаи на употреба с агенти
- Използвате разширени модели, включително работни потоци, междинен софтуер и наблюдаемост

## Примерен код 

Примерен код за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можете да намерите в това хранилище във файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Запознаване с Microsoft Agent Framework

![Въведение във Framework](../../../translated_images/bg/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) е унифицираната рамка на Microsoft за създаване на AI агенти. Тя осигурява гъвкавост за справяне с голямото разнообразие от случаи на употреба с агенти в производствени и изследователски среди, включително:

- **Последователно оркестриране на агенти** в сценарии, при които са необходими работни потоци стъпка по стъпка.
- **Едновременно оркестриране** в сценарии, при които агентите трябва да изпълняват задачи по едно и също време.
- **Оркестриране чрез групов чат** в сценарии, при които агентите могат да работят съвместно по една задача.
- **Оркестриране чрез предаване на задачи** в сценарии, при които агентите си предават задачата, докато подзадачите бъдат изпълнени.
- **Магнитно оркестриране** в сценарии, при които управляващ агент създава и променя списък със задачи и координира подагентите за изпълнението им.

За внедряване на AI агенти в производствена среда MAF включва и функции за:

- **Наблюдаемост** чрез OpenTelemetry, където всяко действие на AI агента, включително извиквания на инструменти, стъпки на оркестриране и потоци на разсъждение, както и наблюдение на производителността чрез таблата на Microsoft Foundry.
- **Сигурност** чрез нативно хостване на агентите в Microsoft Foundry, което включва контроли за сигурност като ролеви достъп, обработка на лични данни и вградена безопасност на съдържанието.
- **Устойчивост** — нишките и работните потоци на агентите могат да се поставят на пауза, да се възобновяват и да се възстановяват след грешки, което позволява по-продължително изпълнение на процеси.
- **Контрол** — поддържат се работни потоци с участие на човек, при които задачите се обозначават като изискващи човешко одобрение.

Microsoft Agent Framework също така е проектирана за оперативна съвместимост чрез:

- **Независимост от облачния доставчик** — агентите могат да работят в контейнери, локално и в различни облаци.
- **Независимост от доставчика** — агентите могат да се създават чрез предпочитания от вас SDK, включително Azure OpenAI и OpenAI
- **Интегриране на отворени стандарти** — агентите могат да използват протоколи като Agent-to-Agent(A2A) и Model Context Protocol (MCP), за да откриват и използват други агенти и инструменти.
- **Добавки и конектори** — могат да се осъществяват връзки към услуги за данни и памет като Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Нека видим как тези функции се прилагат към някои от основните концепции на Microsoft Agent Framework.

Изпълнявайте кода си с Microsoft Agent Framework локално, внедрете го в Microsoft Foundry като хостван агент или го свържете с агент на Foundry, създаден чрез подкана. Използването на агент, създаден чрез подкана, означава, че Foundry изпълнява оркестрирането на този агент; внедряването на хостван агент означава, че вашият код управлява оркестрирането, а Foundry — хостването. Прегледайте [Кратък преглед на типовете агенти на Microsoft в урок 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), за да разграничите избора на рамка от избора на среда за изпълнение и хостинг.

## Основни концепции на Microsoft Agent Framework

### Агенти

![Agent Framework](../../../translated_images/bg/agent-components.410a06daf87b4fef.webp)

**Създаване на агенти**

Агентът се създава чрез дефиниране на услугата за извод (доставчика на LLM),
набор от инструкции, които AI агентът трябва да следва, и присвоен `name`.
Инсталирайте зависимостите за курса и конфигурирайте проекта си в Microsoft Foundry
с помощта на [ръководството за настройка на курса](../00-course-setup/README.md), преди да изпълните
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

За самостоятелна крайна точка на Azure OpenAI вижте [пример с Azure OpenAI от урок 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework включва и два клиента за OpenAI. Разликата между тях е в това кой
API извикват:

• **`OpenAIChatClient`**: Използва Responses API — по-новия API, който този курс използва за агенти и инструменти.

• **`OpenAIChatCompletionClient`**: Използва Chat Completions API — по-стария API от типа „изпрати съобщения, получи съобщение в отговор“, който все още се използва от много съществуващи приложения.

В този курс и двата клиента се свързват с внедрен модел в Microsoft Foundry. Подавате им
`azure_endpoint` и `credential`, като използвате стойностите `AZURE_OPENAI_ENDPOINT` и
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
името на вашето внедряване във Foundry, затова следва
[графика за извеждане от употреба на модели във Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
а не тази на OpenAI.

За крайна точка на Chat Completions, съвместима с OpenAI, посочете нейния базов URL адрес и модел.
Този пример с [MiniMax](https://platform.minimaxi.com/) изисква и `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За отдалечени агенти, които използват протокола A2A, вижте [пример с A2A от урок 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Изпълнение на агенти**

Използвайте `agent.run()` за пълен отговор. За да получавате актуализации при пристигането им,
обхождайте `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

За всяко изпълнение на агент могат да се зададат и опции за персонализиране на параметри, например `max_tokens`, който агентът използва, `tools`, които агентът може да извиква, и дори самия `model`, използван за агента.

Това е полезно в случаите, когато за изпълнението на дадена потребителска задача са необходими конкретни модели или инструменти.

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

**Сесии на агенти**

Използвайте `agent.create_session()` и подавайте същата сесия при всяко изпълнение, за да запазите
състоянието на разговора между отделните обмени. Изпълнение без сесия не споделя контекст
с последващо изпълнение.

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

Агентите взаимодействат с инструменти и LLM, за да изпълняват потребителски задачи. В определени сценарии искаме да извършим действие или да проследим взаимодействията между тях. Междинният софтуер за агенти ни позволява да го направим чрез:

*Междинен софтуер за функции*

Този междинен софтуер ни позволява да изпълним действие между агента и функцията/инструмента, който той ще извиква. Например, той може да се използва, когато искате да записвате информация за извикването на функцията.

В кода по-долу `next` определя дали да бъде извикан следващият междинен софтуер или самата функция.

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

*Междинен софтуер за чат*

Този междинен софтуер ни позволява да изпълним действие или да го регистрираме между агента и заявките към LLM.

Той съдържа важна информация, като например `messages`, които се изпращат към услугата за AI.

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

**Памет на агента**

В [урока за паметта на агентите](../13-agent-memory/README.md) видяхте защо паметта е важна:
тя позволява на агента да помни какво сте му казали, така че да не се налага да се повтаряте.
Microsoft Agent Framework ви предоставя три основни компонента за памет, като всеки от тях
надгражда предходния. Не е нужно да използвате и трите едновременно. Започнете със сесиите и
добавете останалите, когато агентът ви има нужда от тях.

*Краткосрочна памет със сесии*

**Сесията** съхранява историята на един разговор. Представете си я като бележник, който агентът
използва, докато разговаряте. Запознахте се със сесиите в раздела „Сесии на агенти“ по-горе:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Не е нужно да настройвате нищо допълнително. Agent Framework съхранява съобщенията в сесията
вместо вас, като използва вграден **доставчик на история** (компонент, който зарежда и записва съобщения),
наречен `InMemoryHistoryProvider`. Този бележник остава само докато програмата ви работи.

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

Понякога агентът трябва да помни факт в рамките на *различни* разговори, например
любимото място на пътник. За това служи **доставчикът на контекст**. Това е малък клас с
две куки, които Agent Framework извиква при всяко изпълнение:

• **`before_run`**: Изпълнява се преди извикването на модела. Използвайте го, за да добавите това, което агентът трябва да помни, например „Този пътник предпочита място до прозореца“.

• **`after_run`**: Изпълнява се след отговора на модела. Използвайте го, за да откривате нови факти, които си струва да бъдат запазени.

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

За да го използвате, подайте доставчика на `as_agent()` заедно със същия `client`, който сте създали в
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

Второто изпълнение започва с нова сесия, така че не може да види първия разговор. Агентът
все пак предлага място до прозореца, защото `before_run` е добавил запазеното предпочитание
към инструкциите му. Сесиите продължават да работят както преди: Agent Framework автоматично добавя
вградения доставчик на история, освен ако не зададете свой собствен.

В този пример предпочитанията се съхраняват в паметта за всички потребители, което е подходящо за обучение.
В истинско приложение бихте ги запазили за всеки потребител поотделно в база данни. Готовите услуги за памет се интегрират
по същия начин. Например, незадължителният пакет `agent-framework-mem0` (предварителна версия
към момента на писане) предоставя `Mem0ContextProvider`, който съхранява спомени в
[Mem0](../13-agent-memory/README.md#mem0).

**Наблюдаемост на агентите**

Наблюдаемостта е важна за създаването на надеждни и лесни за поддръжка системи с агенти. MAF се интегрира с OpenTelemetry, за да осигури проследяване и метрики за по-добра наблюдаемост.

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

MAF предлага работни потоци с предварително дефинирани стъпки за изпълнение на задача, които включват AI агенти като компоненти в тези стъпки.

Работните потоци се състоят от различни компоненти, които осигуряват по-добър контрол върху потока на изпълнение. Те също така позволяват **оркестриране на множество агенти** и **създаване на контролни точки** за запазване на състоянието на работния поток.

Основните компоненти на работния поток са:

**Изпълнители**

Изпълнителите получават входни съобщения, изпълняват възложените им задачи и след това генерират изходно съобщение. Така работният поток напредва към изпълнението на по-голямата задача. Изпълнителите могат да бъдат AI агенти или персонализирана логика.

**Ръбове**

Ръбовете се използват за дефиниране на потока от съобщения в работен поток. Те могат да бъдат:

*Преки ръбове* - Прости връзки едно към едно между изпълнители:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Условни ръбове* - Активират се след изпълнението на определено условие. Например, когато няма свободни хотелски стаи, изпълнителят може да предложи други варианти.

*Ръбове тип switch-case* - Насочват съобщенията към различни изпълнители въз основа на зададени условия. Например, ако клиентът, който пътува, има приоритетен достъп, задачите му ще се обработват чрез друг работен поток.

*Разклоняващи ръбове* - Изпращат едно съобщение към множество цели.

*Събиращи ръбове* - Събират множество съобщения от различни изпълнители и ги изпращат към една цел.

**Събития**

Проверявайте `event.type` във всеки `WorkflowEvent`, за да видите какво се е случило:

- `started` - Изпълнението на работния поток започва
- `output` - Работният поток генерира изход в `event.data`
- `failed` - Работният поток приключва с грешка
- `executor_invoked` - Изпълнител започва обработка
- `executor_completed` - Изпълнител завършва обработка
- `request_info` - Изпълнител иска входни данни. Използвайте `event.request_id`, за да изпратите отговора.

## Разширени модели в MAF

Разделите по-горе обхващат основните концепции на Microsoft Agent Framework. Когато създавате по-сложни агенти, обмислете следните разширени модели:

- **Композиция на междинен софтуер**: Свързвайте множество обработчици на междинен софтуер (регистриране, удостоверяване, ограничаване на честотата) чрез междинен софтуер за функции и чат, за да контролирате поведението на агента с висока прецизност.
- **Контролни точки в работния поток**: Използвайте събитията и сериализацията на работния поток, за да запазвате и възобновявате продължително изпълнявани процеси на агенти.
- **Динамичен избор на инструменти**: Комбинирайте RAG върху описанията на инструментите с регистрацията на инструменти в MAF, за да предлагате за всяка заявка само подходящите инструменти.
- **Предаване между множество агенти**: Използвайте ръбовете на работния поток и условното маршрутизиране, за да оркестрирате предаването на задачи между специализирани агенти.

## Хостване на агенти LangChain / LangGraph в Microsoft Foundry

Microsoft Agent Framework е **съвместим с други рамки** — не сте ограничени до агенти, написани с MAF. Ако вече имате агент, създаден с **LangChain** или **LangGraph**, можете да го изпълнявате като **хостван агент в Microsoft Foundry**, така че Foundry да управлява средата за изпълнение, сесиите, мащабирането, идентичността и крайните точки на протоколите вместо вас, докато логиката на агента ви остава в LangGraph.

Това става с пакета `langchain_azure_ai.agents.hosting`, който предоставя компилиран граф на LangGraph чрез същите протоколи, използвани от хостваните агенти на Foundry.

**1. Инсталирайте допълнението за хостване:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Допълнението `hosting` инсталира библиотеките за протоколите на Foundry: `azure-ai-agentserver-responses` (крайната точка `/responses`, съвместима с OpenAI) и `azure-ai-agentserver-invocations` (общата крайна точка `/invocations`).

**2. Изберете протокол за хостване:**

| Протокол | Клас за хостване | Крайна точка | Използвайте, когато |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Искате чат, съвместим с OpenAI, поточно предаване, история на отговорите и обвързване на разговори — препоръчителният избор по подразбиране за разговорни агенти. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Нуждаете се от персонализирана JSON структура, крайна точка в стил уебхук или обработка, която не е разговорна. |

Тъй като **Responses API е основният API за разработване на агенти във Foundry**, за повечето агенти започнете с `ResponsesHostServer`.

**3. Конфигурирайте променливите на средата** (първо `az login`, за да може `DefaultAzureCredential` да се удостовери):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Когато по-късно агентът работи като хостван агент във Foundry, платформата автоматично задава `FOUNDRY_PROJECT_ENDPOINT`.

**4. Предоставете достъп до агент на LangGraph чрез протокола Responses:**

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

Изпълнете го локално с `python main.py`, след което изпратете заявка Responses до `http://localhost:8088/responses`.

**Основни характеристики:**

- **Разговори**: Клиентите продължават разговор, като подават `previous_response_id` или идентификатор `conversation`. Ако графът ви е компилиран с контролна точка на LangGraph, Foundry обвързва състоянието на разговора с контролната точка (в продукционна среда използвайте устойчива контролна точка; `MemorySaver` е подходяща за локално тестване).
- **Човек в цикъла**: Ако графът ви използва `interrupt()` на LangGraph, `ResponsesHostServer` показва чакащото прекъсване като елемент `function_call` / `mcp_approval_request` на Responses, а клиентите продължават с подходящ `function_call_output` / `mcp_approval_response`.
- **Разполагане във Foundry**: Този локален пример с `ResponsesHostServer` сам по себе си не е шаблон за разполагане във Foundry. За действително разполагане следвайте актуалното [кратко ръководство за хоствани агенти](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), изберете пътя за LangChain/LangGraph и използвайте поддържания [пример за хостван агент във Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Разполагането изисква ролята **Foundry Project Manager** и допълнителни предварителни условия за проекта; прегледайте шаблона, преди да осигурите ресурсите.

Изпълнима локална версия на този пример се намира в [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За пълното ръководство за хостване на LangGraph, включително протокола Invocations, персонализираните схеми на заявките и отстраняването на неизправности, вижте [Хостване на агенти LangGraph като хоствани агенти във Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примерен код 

Примерен код за Microsoft Agent Framework можете да намерите в това хранилище във файловете `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Имате още въпроси относно Microsoft Agent Framework?

Присъединете се към [Discord на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), за да се запознаете с други обучаващи се, да участвате в консултации и да получите отговори на въпросите си за AI агентите.
## Предишен урок

[Памет за AI агенти](../13-agent-memory/README.md)

## Следващ урок

[Създаване на агенти за работа с компютър (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->