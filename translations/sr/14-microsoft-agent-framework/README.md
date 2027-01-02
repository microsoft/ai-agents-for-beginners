# Истраживање Microsoft Agent Framework&#45;а

![Agent Framework](../../../translated_images/sr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Увод

У овој лекцији обрадићемо&#58;

- Разумевање Microsoft Agent Framework&#45;а&#58; кључне функције и вредност  
- Истраживање кључних концепата Microsoft Agent Framework&#45;а
- Напредни MAF обрасци&#58; токови рада, посреднички слој и меморија

## Циљеви учења

По завршетку ове лекције знаћете како да&#58;

- Правите AI агенте спремне за продукционо окружење користећи Microsoft Agent Framework
- Примените основне функције Microsoft Agent Framework&#45;а на своје случајеве употребе агентских система
- Користите напредне обрасце, укључујући токове рада, посреднички слој и уочљивост

## Примери кода 

Примере кода за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можете пронаћи у овом спремишту у директоријумима `xx-python-agent-framework` и `xx-dotnet-agent-framework` датотекама&#46;

## Разумевање Microsoft Agent Framework&#45;а

![Увод у оквир](../../../translated_images/sr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) је Microsoft&#45;ов обједињени оквир за прављење AI агената&#46; Пружа флексибилност за решавање широког спектра случајева употребе агентских система у продукционим и истраживачким окружењима, укључујући&#58;

- **Оркестрација секвенцијалних агената** у случајевима када су потребни токови рада корак по корак&#46;
- **Паралелна оркестрација** у случајевима када агенти треба истовремено да обављају задатке&#46;
- **Оркестрација групног ћаскања** у случајевима када агенти могу заједно да сарађују на једном задатку&#46;
- **Оркестрација предаје** у случајевима када агенти предају задатак један другом по завршетку подзадатака&#46;
- **Магнетна оркестрација** у случајевима када агент&#45;руководилац прави и мења листу задатака и координира подређене агенте како би довршили задатак&#46;

Да би омогућио коришћење AI агената у продукционом окружењу, MAF обухвата и функције за&#58;

- **Уочљивост** помоћу OpenTelemetry&#45;а, који омогућава праћење сваке радње AI агента, укључујући позивање алата, кораке оркестрације, токове расуђивања и надзор перформанси преко контролних табли Microsoft Foundry&#45;ја&#46;
- **Безбедност** изворним хостовањем агената у Microsoft Foundry&#45;ју, који обухвата безбедносне контроле као што су приступ заснован на улогама, руковање приватним подацима и уграђена безбедност садржаја&#46;
- **Поузданост** јер нити агената и токови рада могу да се паузирају, наставе и опораве од грешака, што омогућава дуготрајне процесе&#46;
- **Контрола** јер су подржани токови рада са учешћем човека, у којима су задаци означени као они за које је потребно људско одобрење&#46;

Microsoft Agent Framework је такође усмерен на интероперабилност кроз&#58;

- **Независност од облака** &#45; Агенти могу да раде у контејнерима, локално и у више различитих облака&#46;
- **Независност од добављача** &#45; Агенте можете правити помоћу жељеног SDK&#45;а, укључујући Azure OpenAI и OpenAI&#46;
- **Интеграција отворених стандарда** &#45; Агенти могу да користе протоколе као што је Agent&#45;to&#45;Agent(A2A) и Model Context Protocol (MCP) за откривање и коришћење других агената и алата&#46;
- **Додаци и конектори** &#45; Могуће је успоставити везе са услугама за податке и меморију, као што су Microsoft Fabric, SharePoint, Pinecone и Qdrant&#46;

Погледајмо како се ове функције примењују на неке од основних концепата Microsoft Agent Framework&#45;а&#46;

Покрените свој Microsoft Agent Framework код локално, примените га у Microsoft Foundry&#45;ју као хостованог агента или га повежите са Foundry prompt агентом&#46; Коришћење prompt агента значи да Foundry управља оркестрацијом тог агента; при примени хостованог агента, оркестрацијом управља ваш код, а Foundry управља хостовањем&#46; Прочитајте [Преглед типова агената у Microsoft&#45;у у лекцији 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) да бисте раздвојили избор оквира од избора окружења за извршавање и хостовања&#46;

## Кључни концепти Microsoft Agent Framework&#45;а

### Агенти

![Agent Framework](../../../translated_images/sr/agent-components.410a06daf87b4fef.webp)

**Прављење агената**

Агент се прави дефинисањем услуге за закључивање (провајдер LLM&#45;а), скупа инструкција које AI агент треба да следи и додељеног
Инсталирајте зависности курса и конфигуришите Microsoft Foundry пројекат `name`.
помоћу
водича за подешавање курса [пре покретања](../00-course-setup/README.md) ових примера&#46;
За самосталну Azure OpenAI крајњу тачку погледајте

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

пример за Azure OpenAI из лекције 2 [Agent Framework обухвата и два OpenAI клијента&#46; Разликују се по томе који](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

API позивају&#58;
Користи Responses API, новији API који овај курс користи за агенте и алате&#46;

• **`OpenAIChatClient`**: Користи Chat Completions API, старији API типа „пошаљи поруке, добиј поруку“, који и даље користе многе постојеће апликације&#46;

• **`OpenAIChatCompletionClient`**: У овом курсу оба клијента се повезују са применом модела у Microsoft Foundry&#45;ју&#46; Проследите им

њих
и `azure_endpoint` , користећи вредности за `credential`и `AZURE_OPENAI_ENDPOINT` из
`AZURE_OPENAI_DEPLOYMENT` водича за подешавање курса [Ако нисте сигурни који да изаберете, изаберите](../00-course-setup/README.md):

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

&#46; Вредност `OpenAIChatClient`је назив примене у Foundry&#45;ју, па се зато прати `model` распоред повлачења Foundry модела
уместо OpenAI&#45;јевог&#46;
[За крајњу тачку Chat Completions компатибилну са OpenAI&#45;јем наведите њену основну URL адресу и модел&#46;](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
Овај

MiniMax
пример такође захтева [За удаљене агенте који користе A2A протокол погледајте](https://platform.minimaxi.com/) пример за A2A из лекције 11 `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Покретање агената [Користите](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**за потпун одговор&#46; Да бисте примали ажурирања чим стигну,**

пролазите кроз `agent.run()` Свако покретање агента може да има и опције за прилагођавање параметара, као што су
које агент користи, `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

које тај агент може да позива, па чак и `max_tokens` самог агента&#46; `tools` Ово је корисно у случајевима када су за обављање корисниковог задатка потребни одређени модели или алати&#46; `model` Алати

Алати се могу дефинисати приликом дефинисања агента&#58;

**као и приликом његовог покретања&#58;**

Сесије агената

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

Користите

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**и прослеђујте исту сесију сваком покретању како бисте сачували**

стање разговора између порука&#46; Покретање без сесије не дели контекст `agent.create_session()` са каснијим покретањем&#46;
Затим можете да серијализујете сесију и сачувате је за каснију употребу&#58;
Посреднички слој агената

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Агенти комуницирају са алатима и LLM&#45;овима да би обавили корисничке задатке&#46; У неким случајевима желимо да извршимо неку радњу или пратимо интеракције између њих&#46; Посреднички слој агената то омогућава кроз&#58;

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Посреднички слој функција**

Овај посреднички слој омогућава извршавање радње између агента и функцијског алата који ће позвати&#46; На пример, може се користити за евидентирање позива функције&#46;

*Посреднички слој за ћаскање*

Овај посреднички слој омогућава извршавање или евидентирање радње између агента и захтева који се шаљу LLM&#45;у&#46;/Садржи важне информације као што су

које се шаљу AI услузи&#46; `next` Меморија агента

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

*У*

лекцији о меморији агената

, видели сте зашто је меморија важна&#58; `messages` она омогућава агенту да запамти шта сте му рекли, тако да не морате да понављате&#46;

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

**Microsoft Agent Framework пружа три основна градивна елемента за меморију, а сваки**

се надовезује на претходни&#46; Не морате одмах да користите сва три&#46; Почните са сесијама и [додајте остале када буду потребне вашем агенту&#46;](../13-agent-memory/README.md)Краткорочна меморија помоћу сесија
Једна
сесија
чува историју једног разговора&#46; Замислите је као бележницу коју агент
води док разговарате&#46; Сесије сте упознали у одељку „Сесије агената“ изнад&#58;

*Не морате ништа додатно да подешавате&#46; Agent Framework чува поруке у сесији*

уместо вас, помоћу уграђеног **провајдера историје** компоненте која учитава и чува поруке
под називом

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

&#46; Ова бележница постоји само док је програм покренут&#46;
Чување разговора за каснију употребу **Да бисте наставили разговор након поновног покретања апликације, сачувајте сесију и поново је учитајте&#46;** (претвара сесију, укључујући њену историју, у обичне податке које можете сачувати као JSON&#58;)
Агент може да одговори „Лисабон“ јер обновљена сесија и даље садржи претходне `InMemoryHistoryProvider`поруке&#46; У стварној апликацији обично бисте чували засебну сесију за сваког корисника у бази података,

*а не у локалној датотеци&#46;*

Дугорочна меморија помоћу провајдера контекста
`to_dict()` Понекад агент треба да запамти чињеницу кроз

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

различите
разговоре, као што је
омиљено седиште путника&#46; За то служи

*провајдер контекста*

&#46; То је мала класа са *две куке које Agent Framework позива при сваком покретању&#58;* Покреће се пре позива модела&#46; Користите га да додате оно што агент треба да запамти, на пример&#58; „Овај путник више воли седиште до прозора“&#46;
Покреће се након одговора модела&#46; Користите га да уочите нове чињенице које вреди сачувати&#46; **Ево малог провајдера који памти једну врсту преференце&#58;** Да бисте га користили, проследите провајдера функцији
са истим

• **`before_run`**: који сте направили на

• **`after_run`**: почетку ове лекције&#58;

Друго покретање започиње нову сесију, па не може да види први разговор&#46; Агент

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

ипак предлаже седиште до прозора јер је `as_agent()` додао сачувану преференцу `client` својим инструкцијама&#46; Сесије и даље раде као и раније&#58; Agent Framework аутоматски додаје свој
уграђени провајдер историје, осим ако не наведете сопствени&#46;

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

Овај пример чува преференце у меморији за све кориснике, што је у реду за учење&#46;
У стварној апликацији чували бисте их по кориснику у бази података&#46; Готове услуге меморије се укључују `before_run` на исти начин&#46; На пример, опциони пакет
пакет
који је у претпрегледној верзији

у време писања овог текста
обезбеђује
, који чува меморије у `agent-framework-mem0` Mem0 (Уочљивост агената
Уочљивост је важна за изградњу поузданих система агентских система који се лако одржавају&#46; MAF се интегрише са OpenTelemetry&#45;ом како би обезбедио праћење и метрике за бољу уочљивост&#46;) Токови рада `Mem0ContextProvider`MAF нуди унапред дефинисане кораке за довршавање задатка, са AI агентима као компонентама тих корака&#46;
[Токови рада се састоје од различитих компоненти које омогућавају бољу контролу тока&#46; Такође омогућавају](../13-agent-memory/README.md#mem0).

**оркестрацију више агената**

и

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

### чување контролних тачака

ради чувања стања токова рада&#46;

Основне компоненте тока рада су&#58; **Извршиоци** Извршиоци примају улазне поруке, обављају додељене задатке, а затим стварају излазну поруку&#46; Тиме се ток рада помера ка довршавању ширег задатка&#46; Извршиоци могу бити AI агенти или прилагођена логика&#46; **Гране** Гране дефинишу ток порука у току рада&#46; Могу бити&#58;

Директне гране

**&#45; Једноставне везе један&#45;према&#45;један између извршилаца&#58;**

Условне гране

**&#45; Активирају се када се испуни одређени услов&#46; На пример, ако нема слободних хотелских соба, извршилац може да предложи друге могућности&#46;**

Гране типа switch&#45;case

*&#45; Усмеравају поруке различитим извршиоцима на основу дефинисаних услова&#46; На пример, ако путник има приоритетни приступ, његовим задацима ће управљати други ток рада&#46;* Гране за слање ка више одредишта

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*&#45; Шаљу једну поруку на више одредишта&#46;* Гране за прикупљање

*&#45; Прикупљају више порука од различитих извршилаца и шаљу их једном одредишту&#46;* Догађаји

*Да би омогућио бољу уочљивост токова рада, MAF пружа уграђене догађаје извршавања, укључујући&#58;* &#45; Започиње извршавање тока рада

*&#45; Ток рада производи излаз* &#45; У току рада долази до грешке

**&#45; Извршилац започиње обраду**

&#45; Извршилац завршава обраду

- `WorkflowStartedEvent`  &#45; Издаје се захтев
- `WorkflowOutputEvent` Напредни MAF обрасци
- `WorkflowErrorEvent` Одељци изнад покривају кључне концепте Microsoft Agent Framework&#45;а&#46; Док правите сложеније агенте, размотрите следеће напредне обрасце&#58;
- `ExecutorInvokeEvent`  Компоновање посредничких слојева
- `ExecutorCompleteEvent`  Повежите више руковалаца посредничког слоја
- `RequestInfoEvent` евидентирање, аутентификација, ограничавање учесталости захтева

## помоћу посредничког слоја функција и ћаскања ради прецизне контроле понашања агента&#46;

Чување контролних тачака тока рада

- **Користите догађаје тока рада и серијализацију да сачувате и наставите дуготрајне процесе агената&#46;**: Динамички избор алата (Комбинујте RAG над описима алата са регистрацијом алата у MAF&#45;у како бисте за сваки упит понудили само релевантне алате&#46;) Предаја између више агената
- **Користите гране тока рада и условно усмеравање да бисте оркестрирали предају задатака између специјализованих агената&#46;**: Хостовање LangChain
- **и LangGraph агената у Microsoft Foundry&#45;ју**: Хостовање LangChain&#45;а
- **LangGraph агената у Microsoft Foundry&#45;ју**: Хостовање агената LangChain

## Хостовање LangChain / LangGraph агената у Microsoft Foundry&#45;ју

Microsoft Agent Framework је **интероперабилан са другим оквирима** — нисте ограничени на агенте написане помоћу MAF-а. Ако већ имате агента направљеног помоћу **LangChain-а** или **LangGraph-а**, можете да га покренете као **хостованог агента у Microsoft Foundry-ју** тако да Foundry управља окружењем за извршавање, сесијама, скалирањем, идентитетом и крајњим тачкама протокола уместо вас, док логика вашег агента остаје у LangGraph-у.

То се ради помоћу `langchain_azure_ai.agents.hosting` пакета, који излаже компајлирани LangGraph граф преко истих протокола које користе хостовани агенти у Foundry-ју.

**1. Инсталирајте додатак за хостовање:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додатак `hosting` инсталира библиотеке протокола Foundry-ја: `azure-ai-agentserver-responses` (компатибилну са OpenAI-јем `/responses` крајњу тачку) и `azure-ai-agentserver-invocations` (генеричку `/invocations` крајњу тачку).

**2. Изаберите протокол за хостовање:**

| Протокол | Класа хоста | Крајња тачка | Користите када |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Желите разговор са OpenAI-компатибилношћу, стриминг, историју одговора и повезивање порука у разговор — препоручени подразумевани избор за разговорне агенте. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Потребни су вам прилагођени JSON облик, крајња тачка у стилу веб-хука или обрада која није разговорна. |

Пошто је **Responses API примарни API за развој агената у Foundry-ју**, почните са `ResponsesHostServer` за већину агената.

**3. Подесите променљиве окружења** (`az login` прво да би `DefaultAzureCredential` могао да се аутентификује):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Када се агент касније покрене као хостовани агент у Foundry-ју, платформа аутоматски прослеђује `FOUNDRY_PROJECT_ENDPOINT` .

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

- **Разговори**: Клијенти настављају разговор тако што прослеђују `previous_response_id` или `conversation` ИД. Ако је ваш граф компајлиран помоћу LangGraph контролне тачке, Foundry везује стање разговора за контролну тачку (у продукцији користите трајну контролну тачку; `MemorySaver` довољан је за локално тестирање).
- **Човек у петљи**: Ако ваш граф користи LangGraph `interrupt()`, `ResponsesHostServer` излаже прекид на чекању као ставку Responses, а клијенти настављају са одговарајућим `function_call` / `mcp_approval_request` ставкама, а клијенти настављају са одговарајућим `function_call_output` / `mcp_approval_response`.
- **Примена у Foundry-ју**: Овај локални `ResponsesHostServer` пример сам по себи није шаблон за примену у Foundry-ју. За стварну примену пратите актуелни [водич за брзи почетак рада са хостованим агентом](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), изаберите путању LangChain-а за/LangGraph и користите одржавани [пример хостованог агента у Foundry-ју](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). За примену су потребни **улога Foundry Project Manager** и додатни предуслови пројекта; прегледајте шаблон пре него што обезбедите ресурсе.

Извршна локална верзија овог примера налази се у [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За комплетан водич за хостовање LangGraph-а, укључујући протокол Invocations, прилагођене шеме захтева и решавање проблема, погледајте [Хостујте LangGraph агенте као хостоване агенте у Foundry-ју](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примери кода 

Примере кода за Microsoft Agent Framework можете пронаћи у овом спремишту у директоријуму `xx-python-agent-framework` и `xx-dotnet-agent-framework` датотекама.

## Имате још питања о Microsoft Agent Framework-у?

Придружите се серверу [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге полазнике, присуствовали терминима за консултације и добили одговоре на питања о AI агентима.
## Претходна лекција

[Меморија за AI агенте](../13-agent-memory/README.md)

## Следећа лекција

[Израда агената за управљање рачунаром (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->