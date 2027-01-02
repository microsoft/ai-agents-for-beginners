# Истраживање Microsoft Agent Framework-а

![Agent Framework](../../../translated_images/sr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Увод

У овој лекцији обрадићемо:

- Разумевање Microsoft Agent Framework-а: кључне функције и вредност  
- Истраживање кључних концепата Microsoft Agent Framework-а
- Напредни MAF обрасци: токови рада, посреднички слој и меморија

## Циљеви учења

По завршетку ове лекције знаћете како да:

- Креирате продукцијски спремне AI агенте користећи Microsoft Agent Framework
- Примените основне функције Microsoft Agent Framework-а на своје случајеве употребе агената
- Користите напредне обрасце, укључујући токове рада, посреднички слој и опсервабилност

## Примери кода 

Примери кода за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) налазе се у овом спремишту, у датотекама `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Разумевање Microsoft Agent Framework-а

![Framework Intro](../../../translated_images/sr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) је обједињени Microsoft-ов оквир за прављење AI агената. Нуди флексибилност за обраду широког спектра случајева употребе агената у продукцијским и истраживачким окружењима, укључујући:

- **Оркестрацију секвенцијалних агената** у сценаријима који захтевају токове рада корак по корак.
- **Паралелну оркестрацију** у сценаријима у којима агенти морају да обављају задатке истовремено.
- **Оркестрацију групног ћаскања** у сценаријима у којима агенти могу заједно да сарађују на једном задатку.
- **Оркестрацију предаје** у сценаријима у којима агенти предају задатак један другом по завршетку подзадатака.
- **Магнетну оркестрацију** у сценаријима у којима менаџерски агент креира и мења листу задатака и координира подагенте ради њиховог довршавања.

Да би омогућио примену AI агената у продукцијском окружењу, MAF укључује и функције за:

- **Опсервабилност** помоћу OpenTelemetry-а, где се прати свака радња AI агента, укључујући позивање алата, кораке оркестрације и токове закључивања, а учинак се надгледа путем контролних табли Microsoft Foundry-ја.
- **Безбедност** тако што се агенти изворно хостују на Microsoft Foundry-ју, који обухвата безбедносне контроле попут приступа заснованог на улогама, руковања приватним подацима и уграђене заштите садржаја.
- **Поузданост** јер се нити агената и токови рада могу паузирати, наставити и опоравити од грешака, што омогућава дуже процесе.
- **Контролу** јер су подржани токови рада са човеком у петљи, у којима се задаци означавају као они који захтевају људско одобрење.

Microsoft Agent Framework такође је осмишљен да буде интероперабилан кроз:

- **Независност од облака** — агенти могу да раде у контејнерима, локално и у различитим облацима.
- **Независност од добављача** — агенти се могу креирати помоћу жељеног SDK-а, укључујући Azure OpenAI и OpenAI.
- **Интеграцију отворених стандарда** — агенти могу да користе протоколе као што су Agent-to-Agent (A2A) и Model Context Protocol (MCP) да би откривали и користили друге агенте и алате.
- **Додатке и конекторе** — везе се могу успоставити са сервисима за податке и меморију као што су Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Погледајмо како се ове функције примењују на неке од основних концепата Microsoft Agent Framework-а.

Покрените Microsoft Agent Framework код локално, примените га у Microsoft Foundry-ју као хостованог агента или га повежите са Foundry prompt агентом. Када користите prompt агента, Foundry извршава оркестрацију тог агента; када примените хостованог агента, ваш код управља оркестрацијом, а Foundry управља хостовањем. Погледајте [преглед типова Microsoft агената у лекцији 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) да бисте разликовали избор оквира од избора окружења за извршавање и хостовање.

## Кључни концепти Microsoft Agent Framework-а

### Агенти

![Agent Framework](../../../translated_images/sr/agent-components.410a06daf87b4fef.webp)

**Креирање агената**

Агент се креира тако што се дефинише сервис за закључивање (добављач LLM-а), скуп
упутстава којих AI агент треба да се придржава и додељени `name`.
Инсталирајте зависности курса и конфигуришите свој Microsoft Foundry пројекат
помоћу [упутства за подешавање курса](../00-course-setup/README.md) пре него што покренете
ове примере.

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

За самосталну Azure OpenAI крајњу тачку погледајте [пример за Azure OpenAI у лекцији 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework укључује и два OpenAI клијента. Разликују се по томе који
API позивају:

• **`OpenAIChatClient`**: користи Responses API, новији API који овај курс користи за агенте и алате.

• **`OpenAIChatCompletionClient`**: користи Chat Completions API, старији API типа „пошаљи поруке, добиј поруку назад“, који многе постојеће апликације и даље користе.

У овом курсу оба клијента се повезују са применом модела у Microsoft Foundry-ју. Проследите им
`azure_endpoint` и `credential`, користећи вредности `AZURE_OPENAI_ENDPOINT` и
`AZURE_OPENAI_DEPLOYMENT` из [упутства за подешавање курса](../00-course-setup/README.md):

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

Ако нисте сигурни који да изаберете, изаберите `OpenAIChatClient`. Вредност `model` је
назив ваше Foundry примене, па се на њу примењује
[распоред повлачења Foundry модела](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
а не распоред компаније OpenAI.

За крајњу тачку Chat Completions компатибилну са OpenAI-јем наведите њену основну URL адресу и модел.
Овај пример са [MiniMax-ом](https://platform.minimaxi.com/) захтева и `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За удаљене агенте који користе протокол A2A погледајте [пример за A2A у лекцији 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Покретање агената**

Користите `agent.run()` да бисте добили потпун одговор. Да бисте примали ажурирања чим стигну,
пролазите кроз `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Свако покретање агента може да има и опције за прилагођавање параметара као што су `max_tokens` које агент користи, `tools` које агент може да позове, па чак и сам `model` који се користи за агента.

Ово је корисно у случајевима када су за обављање корисниковог задатка потребни одређени модели или алати.

**Алати**

Алати се могу дефинисати приликом дефинисања агента:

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

као и приликом покретања агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сесије агената**

Користите `agent.create_session()` и проследите исту сесију сваком покретању да бисте сачували
стање разговора између потеза. Покретање без сесије не дели контекст
са каснијим покретањем.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Затим можете да серијализујете сесију и сачувате је за каснију употребу:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Посреднички слој агента**

Агенти ступају у интеракцију са алатима и LLM-овима како би обавили корисникове задатке. У одређеним сценаријима желимо да извршимо радњу или пратимо активности током тих интеракција. Посреднички слој агента то омогућава путем:

*Посредничког слоја функција*

Овај посреднички слој нам омогућава да извршимо радњу између агента и функције/алата који ће позвати. На пример, могао би да се користи када желите да евидентирате позив функције.

У коду испод, `next` одређује да ли треба позвати следећи посреднички слој или саму функцију.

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

*Посредничког слоја за ћаскање*

Овај посреднички слој нам омогућава да извршимо или евидентирамо радњу између агента и захтева упућених LLM-у.

Садржи важне информације као што је `messages` који се шаљу AI сервису.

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

**Меморија агента**

У [лекцији о меморији агента](../13-agent-memory/README.md) видели сте зашто је меморија важна:
она омогућава агенту да запамти шта сте му рекли, па не морате да се понављате.
Microsoft Agent Framework нуди три основна елемента за меморију и сваки се
надовезује на претходни. Не морате одмах да користите сва три. Почните са сесијама и
додајте остале када буду потребне вашем агенту.

*Краткорочна меморија помоћу сесија*

**Сесија** садржи историју једног разговора. Замислите је као бележницу коју агент
води док разговарате. Са сесијама сте се упознали у претходном одељку „Сесије агената“:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Не морате ништа додатно да подешавате. Agent Framework чува поруке у сесији
уместо вас помоћу уграђеног **добављача историје** (компоненте која учитава и чува поруке)
под називом `InMemoryHistoryProvider`. Ова бележница траје само док је ваш програм покренут.

*Чување разговора за каснију употребу*

Да бисте наставили разговор након поновног покретања апликације, сачувајте сесију и поново је учитајте.
`to_dict()` претвара сесију, укључујући њену историју, у обичне податке које можете да сачувате као JSON:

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

Агент може да одговори „Лисабон“ јер обновљена сесија и даље садржи раније
поруке. У стварној апликацији обично бисте чували по једну сесију за сваког корисника у бази података,
а не у локалној датотеци.

*Дугорочна меморија помоћу добављача контекста*

Понекад агент треба да запамти чињеницу и кроз *различите* разговоре, као што је
омиљено седиште путника. За то служи **добављач контекста**. То је мала класа са
две функције-повратнице које Agent Framework позива при сваком покретању:

• **`before_run`**: покреће се пре позива модела. Користите је да додате оно што агент треба да запамти, на пример: „Овај путник више воли седиште до прозора“.

• **`after_run`**: покреће се након одговора модела. Користите је да откријете нове чињенице које вреди сачувати.

Ево једноставног добављача који памти једну врсту склоности:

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

Да бисте га користили, проследите добављача у `as_agent()` заједно са истим `client` који сте креирали на
почетку ове лекције:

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

Друго покретање започиње нову сесију, па не може да види први разговор. Агент
ипак предлаже седиште до прозора, јер је `before_run` додао сачувану склоност
у своја упутства. И сесије и даље раде као и раније: Agent Framework аутоматски додаје
уграђени добављач историје, осим ако не наведете сопствени.

Овај пример чува склоности за све кориснике у меморији, што је сасвим у реду за учење.
У стварној апликацији чували бисте их за сваког корисника у бази података. Готови сервиси за меморију се
прикључују на исти начин. На пример, опциони пакет `agent-framework-mem0` (у претпрегледној верзији
у тренутку писања) пружа `Mem0ContextProvider`, који чува меморије у
[Mem0](../13-agent-memory/README.md#mem0).

**Опсервабилност агента**

Опсервабилност је важна за изградњу поузданих система агената који се лако одржавају. MAF се интегрише са OpenTelemetry-јем како би обезбедио праћење и метрике за бољу опсервабилност.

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

### Токови рада

MAF нуди токове рада који представљају унапред дефинисане кораке за обављање задатка и који укључују AI агенте као компоненте тих корака.

Токови рада састоје се од различитих компоненти које омогућавају бољу контролу тока. Они такође омогућавају **оркестрацију више агената** и **контролне тачке** за чување стања токова рада.

Основне компоненте тока рада су:

**Извршиоци**

Извршиоци примају улазне поруке, обављају додељене задатке, а затим производе излазну поруку. Тиме се ток рада помера ка довршавању ширег задатка. Извршиоци могу бити AI агенти или прилагођена логика.

**Везе**

Везе се користе за дефинисање тока порука у току рада. Могу бити:

*Директне везе* — једноставне везе један-на-један између извршилаца:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Условне везе* — активирају се када се испуни одређени услов. На пример, када нема слободних хотелских соба, извршилац може да предложи друге могућности.

*Везе типа switch-case* — усмеравају поруке различитим извршиоцима на основу дефинисаних услова. На пример, ако путник има приоритетни приступ, његовим задацима ће се бавити други ток рада.

*Везе типа fan-out* — шаљу једну поруку већем броју циљева.

*Везе типа fan-in* — прикупљају више порука од различитих извршилаца и шаљу их једном циљу.

**Догађаји**

Проверите `event.type` за сваки `WorkflowEvent` да бисте видели шта се догодило:

- `started` — извршавање тока рада почиње
- `output` — ток рада производи излаз у `event.data`
- `failed` — ток рада се прекида због грешке
- `executor_invoked` — извршилац почиње обраду
- `executor_completed` — извршилац завршава обраду
- `request_info` — извршилац тражи улаз. Користите `event.request_id` да бисте послали одговор.

## Напредни MAF обрасци

Претходни одељци обрађују кључне концепте Microsoft Agent Framework-а. Док правите сложеније агенте, размотрите следеће напредне обрасце:

- **Композиција посредничких слојева**: повежите више руковалаца посредничког слоја (евидентирање, аутентификација, ограничавање броја захтева) помоћу посредничких слојева функција и ћаскања да бисте прецизно контролисали понашање агента.
- **Контролне тачке тока рада**: користите догађаје тока рада и серијализацију да бисте сачували и наставили дуготрајне процесе агената.
- **Динамички избор алата**: комбинујте RAG над описима алата са MAF-овом регистрацијом алата да бисте за сваки упит понудили само релевантне алате.
- **Предаја између више агената**: користите везе тока рада и условно усмеравање за оркестрацију предаје између специјализованих агената.

## Хостовање LangChain / LangGraph агената на Microsoft Foundry-ју

Microsoft Agent Framework је **интероперабилан са оквирима** — нисте ограничени на агенте написане помоћу MAF-а. Ако већ имате агента направљеног помоћу **LangChain-а** или **LangGraph-а**, можете га покренути као **Microsoft Foundry хостованог агента**, тако да Foundry управља окружењем за извршавање, сесијама, скалирањем, идентитетом и крајњим тачкама протокола уместо вас, док логика вашег агента остаје у LangGraph-у.

Ово се постиже помоћу пакета `langchain_azure_ai.agents.hosting`, који излаже компајлирани LangGraph граф преко истих протокола које користе Foundry хостовани агенти.

**1. Инсталирајте додатак за хостовање:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додатак `hosting` инсталира библиотеке протокола за Foundry: `azure-ai-agentserver-responses` (крајњу тачку `/responses` компатибилну са OpenAI-јем) и `azure-ai-agentserver-invocations` (генеричку крајњу тачку `/invocations`).

**2. Изаберите протокол за хостовање:**

| Протокол | Класа хоста | Крајња тачка | Користите када |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Желите ћаскање компатибилно са OpenAI-јем, стримовање, историју одговора и повезивање разговора — препоручени подразумевани избор за разговорне агенте. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Потребан вам је прилагођени JSON формат, крајња тачка у стилу веб-хука или неконверзациона обрада. |

Пошто је **Responses API примарни API за развој агената у Foundry-ју**, за већину агената почните са `ResponsesHostServer`.

**3. Подесите променљиве окружења** (`az login` прво, како би `DefaultAzureCredential` могао да се аутентификује):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Када агент касније буде покренут као хостовани агент у Foundry-ју, платформа ће аутоматски уметнути `FOUNDRY_PROJECT_ENDPOINT`.

**4. Изложите LangGraph агента преко протокола Responses:**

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

Покрените га локално помоћу `python main.py`, а затим пошаљите захтев Responses на `http://localhost:8088/responses`.

**Кључна понашања:**

- **Разговори**: Клијенти настављају разговор тако што прослеђују `previous_response_id` или ID `conversation`. Ако је ваш граф компајлиран са LangGraph контролном тачком, Foundry повезује стање разговора са контролном тачком (у продукцији користите трајну контролну тачку; `MemorySaver` је довољан за локално тестирање).
- **Човек у петљи**: Ако ваш граф користи LangGraph `interrupt()`, `ResponsesHostServer` приказује чекајући прекид као ставку Responses `function_call` / `mcp_approval_request`, а клијенти настављају са одговарајућим `function_call_output` / `mcp_approval_response`.
- **Примена у Foundry-ју**: Овај локални пример `ResponsesHostServer` сам по себи није шаблон за примену у Foundry-ју. За стварну примену пратите актуелни [кратки водич за хостованог агента](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), изаберите његову путању LangChain/LangGraph и користите одржавани [пример за Foundry хостованог агента](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). За примену су неопходни улога **Foundry Project Manager** и додатни предуслови за пројекат; прегледајте шаблон пре него што обезбедите ресурсе.

Извршна локална верзија овог примера налази се у датотеци [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За комплетан водич за хостовање LangGraph агената, укључујући протокол Invocations, прилагођене шеме захтева и решавање проблема, погледајте [Хостовање LangGraph агената као Foundry хостованих агената](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примери кода 

Примере кода за Microsoft Agent Framework можете пронаћи у овом репозиторијуму, у датотекама `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Имате још питања о Microsoft Agent Framework-у?

Придружите се [Discord серверу Microsoft Foundry-ја](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге који уче, присуствовали терминима за консултације и добили одговоре на питања о AI агентима.
## Претходна лекција

[Меморија за AI агенте](../13-agent-memory/README.md)

## Следећа лекција

[Израда агената за коришћење рачунара (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->