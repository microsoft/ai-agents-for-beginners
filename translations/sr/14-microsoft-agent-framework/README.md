# Истраживање Microsoft Agent Framework-а

![Agent Framework](../../../translated_images/sr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Увод

У овој лекцији обрадићемо:

- Разумевање Microsoft Agent Framework-а: кључне функције и вредност  
- Истраживање кључних концепата Microsoft Agent Framework-а
- Напредни MAF обрасци: токови рада, посреднички софтвер и меморија

## Циљеви учења

По завршетку ове лекције знаћете како да:

- Направите AI агенте спремне за продукциону употребу помоћу Microsoft Agent Framework-а
- Примените основне функције Microsoft Agent Framework-а на своје случајеве употребе агентских система
- Користите напредне обрасце, укључујући токове рада, посреднички софтвер и могућност праћења

## Примери кода 

Примери кода за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) налазе се у овом спремишту, у датотекама `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Разумевање Microsoft Agent Framework-а

![Увод у Framework](../../../translated_images/sr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) је Microsoft-ов обједињени оквир за изградњу AI агената. Нуди флексибилност за решавање широког спектра случајева употребе агентских система у продукционим и истраживачким окружењима, укључујући:

- **Оркестрацију секвенцијалних агената** у сценаријима који захтевају токове рада корак по корак.
- **Конкурентну оркестрацију** у сценаријима у којима агенти треба истовремено да обављају задатке.
- **Оркестрацију групног ћаскања** у сценаријима у којима агенти могу заједно да сарађују на једном задатку.
- **Оркестрацију предаје задатака** у сценаријима у којима агенти предају задатак један другом по завршетку подзадатака.
- **Магнетну оркестрацију** у сценаријима у којима агент-менаџер креира и мења листу задатака и координира подагенте како би довршили задатак.

Да би омогућио продукциону примену AI агената, MAF обухвата и функције за:

- **Могућност праћења** помоћу OpenTelemetry-ја, где се свака радња AI агента прати, укључујући позивање алата, кораке оркестрације и токове закључивања, а перформансе се надгледају преко Microsoft Foundry контролних табли.
- **Безбедност** кроз изворно хостовање агената на Microsoft Foundry-ју, које обухвата безбедносне контроле као што су приступ заснован на улогама, руковање приватним подацима и уграђена безбедност садржаја.
- **Поузданост** јер се нити агената и токови рада могу паузирати, наставити и опоравити од грешака, што омогућава дуже процесе.
- **Контролу** јер су подржани токови рада са укљученим човеком, у којима су задаци означени као они за које је потребно људско одобрење.

Microsoft Agent Framework је такође усмерен на интероперабилност:

- **Независност од облака** — агенти могу да раде у контејнерима, локално и у више различитих облака.
- **Независност од добављача** — агенти се могу креирати помоћу жељеног SDK-а, укључујући Azure OpenAI и OpenAI
- **Интеграцију отворених стандарда** — агенти могу да користе протоколе као што су Agent-to-Agent(A2A) и Model Context Protocol (MCP) за откривање и коришћење других агената и алата.
- **Додатке и конекторе** — могуће је повезивање са услугама за податке и меморију као што су Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Погледајмо како се ове функције примењују на неке од основних концепата Microsoft Agent Framework-а.

Покрените код Microsoft Agent Framework-а локално, примените га на Microsoft Foundry-ју као хостованог агента или га повежите са Foundry prompt агентом. Коришћење prompt агента значи да Foundry извршава оркестрацију тог агента; применом хостованог агента ваш код управља оркестрацијом, док Foundry управља хостовањем. Прегледајте [кратак преглед типова Microsoft агената у лекцији 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) да бисте разликовали избор оквира од избора окружења за извршавање и хостовање.

## Кључни концепти Microsoft Agent Framework-а

### Агенти

![Agent Framework](../../../translated_images/sr/agent-components.410a06daf87b4fef.webp)

**Креирање агената**

Агент се креира дефинисањем услуге за закључивање (LLM добављача),
скупа упутстава која AI агент треба да следи и додељеног `name`.
Инсталирајте зависности курса и конфигуришите Microsoft Foundry пројекат
помоћу [упутства за подешавање курса](../00-course-setup/README.md) пре покретања
ових примера.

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

За самосталну Azure OpenAI крајњу тачку погледајте [Azure OpenAI пример из лекције 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ако користите и OpenAI, подесите `OPENAI_API_KEY` у свом окружењу. `OpenAIChatClient`
користи Responses API, а `OpenAIChatCompletionClient` користи Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

За крајњу тачку компатибилну са OpenAI Chat Completions-ом наведите њен основни URL и модел.
Овај пример за [MiniMax](https://platform.minimaxi.com/) такође захтева `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За удаљене агенте који користе A2A протокол погледајте [A2A пример из лекције 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Покретање агената**

Користите `agent.run()` за комплетан одговор. Да бисте примали ажурирања чим стигну,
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

Свако покретање агента може имати и опције за прилагођавање параметара као што су `max_tokens` које агент користи, `tools` које тај агент може да позива, па чак и сам `model` који се користи за агента.

Ово је корисно у случајевима када су за довршавање корисниковог задатка потребни одређени модели или алати.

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
стање разговора између порука. Покретање без сесије не дели контекст
са каснијим покретањем.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Затим можете серијализовати сесију и сачувати је за каснију употребу:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Посреднички софтвер агента**

Агенти ступају у интеракцију са алатима и LLM-овима како би обавили корисникове задатке. У одређеним сценаријима желимо да извршимо радњу или пратимо дешавања између тих интеракција. Посреднички софтвер агента то омогућава кроз:

*Посреднички софтвер функција*

Овај посреднички софтвер омогућава нам да извршимо радњу између агента и функције/алата који ће позвати. Пример употребе је случај када желите да евидентирате позив функције.

У коду испод, `next` одређује да ли треба позвати следећи посреднички софтвер или саму функцију.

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

*Посреднички софтвер за ћаскање*

Овај посреднички софтвер омогућава нам да извршимо или евидентирамо радњу између агента и захтева упућених LLM-у.

Садржи важне информације као што је `messages` које се шаљу AI услузи.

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

**Меморија агента**

Као што је обрађено у лекцији `Agentic Memory`, меморија је важан елемент који омогућава агенту да ради у различитим контекстима. MAF нуди неколико различитих врста меморије:

*Складиште у меморији*

Ово је меморија која се чува у сесијама током извршавања апликације.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Трајне поруке*

Ова меморија се користи за чување историје разговора у различитим сесијама. Дефинише се помоћу `chat_message_store_factory` :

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

*Динамичка меморија*

Ова меморија се додаје у контекст пре покретања агената. Може се чувати у спољним услугама као што је mem0:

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

**Могућност праћења агента**

Могућност праћења је важна за изградњу поузданих агентских система који се лако одржавају. MAF се интегрише са OpenTelemetry-јем ради обезбеђивања праћења и мерења за бољу видљивост.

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

MAF нуди токове рада са унапред дефинисаним корацима за обављање задатка, који укључују AI агенте као компоненте у тим корацима.

Токови рада састоје се од различитих компоненти које омогућавају бољу контролу тока. Токови рада омогућавају и **оркестрацију више агената** и **контролне тачке** за чување стања токова рада.

Основне компоненте тока рада су:

**Извршиоци**

Извршиоци примају улазне поруке, обављају додељене задатке, а затим производе излазну поруку. Тиме се ток рада помера напред ка довршавању ширег задатка. Извршиоци могу бити AI агенти или прилагођена логика.

**Гране**

Гране се користе за дефинисање тока порука у току рада. Могу бити:

*Директне гране* — једноставне везе један-према-један између извршилаца:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условне гране* — активирају се када се испуни одређени услов. На пример, када нема слободних хотелских соба, извршилац може да предложи друге опције.

*Гране типа switch-case* — усмеравају поруке различитим извршиоцима на основу дефинисаних услова. На пример, ако путник има приоритетни приступ, његови задаци ће се обрађивати кроз други ток рада.

*Гране за расподелу* — шаљу једну поруку на више одредишта.

*Гране за обједињавање* — прикупљају више порука од различитих извршилаца и шаљу их на једно одредиште.

**Догађаји**

Ради боље видљивости извршавања токова рада, MAF нуди уграђене догађаје који обухватају:

- `WorkflowStartedEvent`  - Извршавање тока рада почиње
- `WorkflowOutputEvent` - Ток рада производи излаз
- `WorkflowErrorEvent` - Ток рада наилази на грешку
- `ExecutorInvokeEvent`  - Извршилац почиње обраду
- `ExecutorCompleteEvent`  -  Извршилац завршава обраду
- `RequestInfoEvent` - Захтев се шаље

## Напредни MAF обрасци

Горњи одељци обрађују кључне концепте Microsoft Agent Framework-а. Док правите сложеније агенте, размотрите следеће напредне обрасце:

- **Компоновање посредничког софтвера**: Повежите више руковалаца посредничким софтвером (евидентирање, потврда идентитета, ограничење учесталости) користећи посреднички софтвер функција и ћаскања ради прецизне контроле понашања агента.
- **Контролне тачке тока рада**: Користите догађаје тока рада и серијализацију да бисте сачували и наставили дуготрајне процесе агената.
- **Динамички избор алата**: Комбинујте RAG претрагу описа алата са регистрацијом алата у MAF-у да бисте за сваки упит приказали само релевантне алате.
- **Предаја задатака између више агената**: Користите гране тока рада и условно усмеравање за оркестрацију предаје задатака између специјализованих агената.

## Хостовање LangChain / LangGraph агената на Microsoft Foundry-ју

Microsoft Agent Framework је **интероперабилан са другим оквирима** — нисте ограничени на агенте написане помоћу MAF-а. Ако већ имате агента направљеног помоћу **LangChain-а** или **LangGraph-а**, можете га покренути као **хостованог агента на Microsoft Foundry-ју**, тако да Foundry управља окружењем за извршавање, сесијама, скалирањем, идентитетом и крајњим тачкама протокола, док логика вашег агента остаје у LangGraph-у.

То се постиже пакетом `langchain_azure_ai.agents.hosting`, који излаже компајлирани LangGraph граф преко истих протокола које користе хостовани агенти на Foundry-ју.

**1. Инсталирајте додатак за хостовање:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Додатак `hosting` инсталира библиотеке протокола за Foundry: `azure-ai-agentserver-responses` (крајњу тачку `/responses` компатибилну са OpenAI-јем) и `azure-ai-agentserver-invocations` (генеричку крајњу тачку `/invocations`).

**2. Изаберите протокол за хостовање:**

| Протокол | Класа хоста | Крајња тачка | Користите када |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Желите OpenAI-компатибилно ћаскање, стриминг, историју одговора и нити разговора — препоручени подразумевани избор за разговорне агенте. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Потребан вам је прилагођени JSON облик, крајња тачка налик веб-куки или неконверзациона обрада. |

Пошто је **Responses API примарни API за развој агентских система на Foundry-ју**, за већину агената почните са `ResponsesHostServer`.

**3. Конфигуришите променљиве окружења** (`az login` најпре, како би `DefaultAzureCredential` могао да се аутентификује):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Када агент касније буде покренут као хостовани агент на Foundry-ју, платформа аутоматски уноси `FOUNDRY_PROJECT_ENDPOINT`.

**4. Изложите LangGraph агента преко Responses протокола:**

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

Покрените га локално помоћу `python main.py`, а затим пошаљите Responses захтев на `http://localhost:8088/responses`.

**Кључна понашања:**

- **Разговори**: Клијенти настављају разговор прослеђивањем `previous_response_id` или ИД-а `conversation`. Ако је граф компајлиран са LangGraph контролном тачком, Foundry повезује стање разговора са контролном тачком (у продукцији користите трајну контролну тачку; `MemorySaver` је погодан за локално тестирање).
- **Човек у петљи**: Ако ваш граф користи LangGraph `interrupt()`, `ResponsesHostServer` приказује нерешени прекид као ставку Responses `function_call` / `mcp_approval_request`, а клијенти настављају са одговарајућим `function_call_output` / `mcp_approval_response`.
- **Примена на Foundry-ју**: Овај локални пример `ResponsesHostServer` сам по себи није шаблон за примену на Foundry-ју. За стварну примену пратите актуелно [брзо упутство за хостоване агенте](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), изаберите путању LangChain/LangGraph и користите одржавани [пример хостованог агента за Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). За примену је потребна улога **Foundry Project Manager** и додатни предуслови пројекта; прегледајте шаблон пре него што обезбедите ресурсе.

Покренута локална верзија овог примера налази се у [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Детаљан водич за хостовање помоћу LangGraph-а, који обухвата протокол Invocations, прилагођене шеме захтева и решавање проблема, потражите у чланку [Хостујте LangGraph агенте као Foundry хостоване агенте](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примери кода 

Примере кода за Microsoft Agent Framework можете пронаћи у овом репозиторијуму у датотекама `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Имате још питања о Microsoft Agent Framework-у?

Придружите се [Microsoft Foundry Discord серверу](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге полазнике, присуствовали консултацијама и добили одговоре на питања о AI агентима.
## Претходна лекција

[Меморија за AI агенте](../13-agent-memory/README.md)

## Следећа лекција

[Израда агената за коришћење рачунара (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->