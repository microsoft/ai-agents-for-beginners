# Истраживање Microsoft Agent Framework-а

![Agent Framework](../../../translated_images/sr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Увод

Ова лекција ће обухватити:

- Разумевање Microsoft Agent Framework-а: Кључне карактеристике и вредност  
- Истраживање кључних појмова Microsoft Agent Framework-а
- Напредни MAF обрасци: Радни токови, middleware и меморија

## Циљеви учења

По завршетку ове лекције, знаћете како да:

- Креирате производно спремне AI агенте коришћењем Microsoft Agent Framework-а
- Примeните основне карактеристике Microsoft Agent Framework-а на ваше случајеве коришћења агената
- Користите напредне обрасце укључујући радне токове, middleware и посматрање

## Примери кода 

Примери кода за [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) можете пронаћи у овом репозиторијуму у фајловима `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Разумевање Microsoft Agent Framework-а

![Framework Intro](../../../translated_images/sr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) је Microsoft-ов унификовани оквир за изградњу AI агената. Нуди флексибилност да се реши широк спектар случајева коришћења агената виђених како у продукцијском, тако и у истраживачком окружењу, укључујући:

- **Секвенцијална оркестрација агената** у сценаријима где су потребни корак по корак радни токови.
- **Паралелна оркестрација** у сценаријима где агенти морају истовремено да заврше задатке.
- **Оркестрација у групном ћаскању** у сценаријима где агенти могу сарађивати на једном задатку.
- **Оркестрација преноса задатака** у сценаријима где агенти предају задатак један другом како се подзадаци завршавају.
- **Магнетна оркестрација** у сценаријима где агент менаџер креира и мења листу задатака и управља координацијом подагената за завршетак задатка.

Да би испоручио AI агенте у продукцији, MAF такође укључује карактеристике за:

- **Посматрање** коришћењем OpenTelemetry где свака акција AI агента, укључујући позив алата, кораке оркестрације, токове размишљања и праћење перформанси преко Microsoft Foundry контролних табли.
- **Безбедност** хостингом агената нативно на Microsoft Foundry-у који укључује безбедносне контроле као што су приступ заснован на улогама, руковање приватним подацима и уграђена безбедност садржаја.
- **Издржљивост** јер се нитеви и радни токови агената могу паузирати, наставити и опоравити од грешака што омогућава дуже трајање процеса.
- **Контрола** јер се подржавају радни токови са човеком у петљи где се задатци означавају као захтев за људско одобрење.

Microsoft Agent Framework је такође фокусиран на интероперабилност кроз:

- **Бити Cloud-agnostic** - Агенти могу да раде у контејнерима, локално и на више различитих облака.
- **Бити Provider-agnostic** - Агенти се могу креирати кроз ваш омиљени SDK укључујући Azure OpenAI и OpenAI
- **Интеграција отворених стандарда** - Агенти могу користити протоколе као што су Agent-to-Agent(A2A) и Model Context Protocol (MCP) за откривање и коришћење других агената и алата.
- **Плугинс и конектори** - Могуће су везе ка сервисима за податке и меморију као што су Microsoft Fabric, SharePoint, Pinecone и Qdrant.

Погледајмо како се ове карактеристике примењују на неке од основних појмова Microsoft Agent Framework-а.

Покрените ваш Microsoft Agent Framework код локално, деплоирајте га на Microsoft Foundry као хостованог агента, или повежите га са Foundry prompt агентом. Коришћење prompt агента значи да Foundry управља оркестрацијом тог агента; док деплојовање хостованог агента значи да ваш код поседује оркестрацију, док Foundry управља хостингом. Погледајте [Microsoft типове агената на први поглед у Лекцији 02](../02-explore-agentic-frameworks/README.md#врсте-microsoft-агената-на-први-поглед) да бисте одвојили избор вашег оквира од ваших избора покретања и хостинга.

## Кључни појмови Microsoft Agent Framework-а

### Агенти

![Agent Framework](../../../translated_images/sr/agent-components.410a06daf87b4fef.webp)

**Креирање агената**

Креирање агента се врши дефинисањем сервиса за закључивање (LLM провајдер), 
скупом упутстава која АИ агент треба да прати, и додељеном `name`.
Инсталирајте зависности курса и конфигуришите свој Microsoft Foundry пројекат
користећи [курсни водич за подешавање](../00-course-setup/README.md) пре покретања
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

За самостални Azure OpenAI крајњи пункт, погледајте [пример из лекције 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ако такође користите OpenAI, подесите `OPENAI_API_KEY` у свом окружењу. `OpenAIChatClient`
користи Responses API а `OpenAIChatCompletionClient` користи Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

За OpenAI-компатибилан Chat Completions крајњи пункт, наведите његов базни URL и модел.
Овај [MiniMax](https://platform.minimaxi.com/) пример такође захтева `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

За удаљене агенте који користе A2A протокол, погледајте [пример из лекције 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Покретање агената**

Користите `agent.run()` за комплетан одговор. Да бисте примали ажурирања како стижу,
итерајте преко `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Сваки покретач агента може имати и опције за прилагођавање параметара као што су `max_tokens` које агент користи, `tools` које агент може позивати, и чак сам `model` који се користи за агента.

Ово је корисно у случајевима када су специфични модели или алати потребни за извршење задатка корисника.

**Алати**

Алати се могу дефинисати и приликом креирања агента:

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

и такође приликом покретања агента:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Сесије агента**

Користите `agent.create_session()` и проследите исту сесију сваки пут да бисте задржали
стање конверзације између корака. Покретање без сесије не дели контекст
са каснијим покретањем.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Можете онда серијализовати сесију да бисте је сачували за каснију употребу:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Међуслој агента**

Агенти комуницирају са алатима и LLM-овима да би обавили корисникове задатке. У неким сценаријима желимо да извршимо или пратимо акцију између тих интеракција. Међуслој агента нам омогућава ову функцију кроз:

*Функцијски међуслој*

Овај међуслој нам дозвољава да извршимо акцију између агента и функције/алата који ће бити позиван. Пример када се ово користи је када желите да направите евиденцију о позиву функције.

У наведеном коду `next` дефинише да ли следећи међуслој или стварна функција треба да буде позвана.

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

*Чат међуслој*

Овај међуслој нам дозвољава да извршимо или забележимо акцију између агента и захтева између LLM-а.

Ово садржи важне информације као што су `messages` који се шаљу сервису вештачке интелигенције.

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

Као што је објашњено у `Agentic Memory` лекцији, меморија је важан елемент који омогућава агенту да ради у различитим контекстима. MAF нуди неколико различитих врста меморија:

*Меморија у меморији*

Ово је меморија која се чува у сесијама током извршавања апликације.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Постојеће поруке*

Ова меморија се користи за чување историје разговора преко различитих сесија. Дефинише се помоћу `chat_message_store_factory` :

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

Ова меморија се додаје у контекст пре него што агенти почну са радом. Ове меморије могу бити складиштене у екстерним услугама као што је mem0:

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

**Надгледање агената**

Надгледање је важно за изградњу поузданих и одрживих агентских система. MAF се интегрише са OpenTelemetry како би пружио праћење и мерење за боље надгледање.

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

### Радни токови

MAF нуди радне токове који су унапред дефинисане фазе за завршетак задатка и садрже AI агенте као компоненте тих фаза.

Радни токови се састоје од различитих компонената које омогућавају бољу контролу протока. Радни токови такође омогућавају **мулти-агентску оркестрацију** и **чување тачака за наставак** како би се сачували стања радног тока.

Основне компоненте радног тока су:

**Извршиоци**

Извршиоци примају улазне поруке, обављају додељене задатке, и затим производе излазну поруку. Ово помера радни ток напред ка завршетку већег задатка. Извршиоци могу бити или AI агенти или прилагођена логика.

**Гране**

Гране се користе за дефинисање тока порука у радном току. Оне могу бити:

*Директне гране* - Једноставне везе један-на-један између извршилаца:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Условне гране* - Активирају се након што је испуњен одређени услов. На пример, када собе у хотелу нису доступне, извршилац може предложити друге опције.

*Гране типа switch-case* - Усмеравају поруке различитим извршиоцима на основу дефинисаних услова. На пример, ако путник има приоритетни приступ, њихови задаци ће бити обрађени кроз други радни ток.

*Разгранате гране* - Слањем једне поруке више одредишта.

*Спојне гране* - Прикупљају више порука од различитих извршилаца и шаљу једном одредишту.

**Догађаји**

Да би обезбедио боље надгледање радних токова, MAF нуди уграђене догађаје за извршење који укључују:

- `WorkflowStartedEvent`  - Започиње извршење радног тока
- `WorkflowOutputEvent` - Радни ток производи излаз
- `WorkflowErrorEvent` - Радни ток наиђе на грешку
- `ExecutorInvokeEvent`  - Извршилац почиње са обрадом
- `ExecutorCompleteEvent`  - Извршилац завршава обраду
- `RequestInfoEvent` - Издаје се захтев

## Напредни MAF обрасци

Горњи одељци покривају кључне концепте Microsoft Agent Framework-a. Како градите сложеније агенте, ево неких напредних образаца за разматрање:

- **Композиција посредника**: Ланчање више посредничких обрађивача (логовање, аутентификација, ограничење брзине) користећи функције и посредништво за ћаскање ради финије контроле понашања агента.
- **Чување тачака радног тока**: Користите догађаје радног тока и серијализацију за чување и наставак дуготрајних процеса агената.
- **Динамичан избор алата**: Комбинујте RAG преко описа алата са регистрацијом алата у MAF-у како бисте приказали само релевантне алате по упиту.
- **Мулти-агентска предаја**: Користите гране радног тока и условно усмеравње за оркестрацију предаје између специјализованих агената.

## Хостинг LangChain / LangGraph агената на Microsoft Foundry

Microsoft Agent Framework је **framework-interoperabilan** — нисте ограничени на агенте написане помоћу MAF. Ако већ имате агента изграђеног са **LangChain** или **LangGraph**, можете га покретати као **Microsoft Foundry hostovanog агента** тако да Foundry управља временом извршавања, сесијама, скалирањем, идентитетом и протоколским крајњим тачкама за вас, док ваша агенцијска логика остаје у LangGraph-у.

Ово се ради са пакетом `langchain_azure_ai.agents.hosting`, који излаже компајлирани LangGraph граф преко истих протокола које користе Foundry hostovani агенти.

**1. Инсталирајте хостинг екстра:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Хостинг екстра `hosting` инсталира Foundry протоколске библиотеке: `azure-ai-agentserver-responses` (OpenAI-компатибилна `/responses` крајња тачка) и `azure-ai-agentserver-invocations` (општа `/invocations` крајња тачка).

**2. Изаберите протокол хостинга:**

| Протокол | Хост класа | Крајња тачка | Користити када |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Желите OpenAI-компатибилни разговор, стриминг, историју одговора и нити конверзације — препоручени подразумевани за разговорне агенте. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Потребан вам је прилагођени JSON облик, вебхук-стилан крајња тачка, или неразговорна обрада. |

Пошто је **Responses API главни API за развој агената у Foundry-ју**, започните са `ResponsesHostServer` за већину агената.

**3. Конфигуришите променљиве окружења** (`az login` прво тако да `DefaultAzureCredential` може да аутентификује):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Када агент касније ради као hostovani агент у Foundry-ју, платформа аутоматски убацује `FOUNDRY_PROJECT_ENDPOINT`.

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

Покрените га локално са `python main.py`, затим пошаљите Responses захтев ка `http://localhost:8088/responses`.

**Кључна понашања:**

- **Конверзације**: Клијенти настављају конверзацију тако што шаљу `previous_response_id` или `conversation` ID. Ако је ваш граф компајлиран са LangGraph checkpointer-ом, Foundry кључује стање конверзације према чекпоинту (користите трајан checkpointer у продукцији; `MemorySaver` је добар за локално тестирање).
- **Човек у петљи**: Ако ваш граф користи LangGraph `interrupt()`, `ResponsesHostServer` приказује неразрешени прекид као Responses `function_call` / `mcp_approval_request` ставку, а клијенти настављају са одговарајућим `function_call_output` / `mcp_approval_response`.
- **Деплој на Foundry**: Користите Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (локално, захтева Docker), затим `azd provision` и `azd deploy`. Деплој hostovanog агента захтева улогу **Foundry Project Manager**.

Покретна верзија овог примера налази се у [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). За пуну обуку (Invocations протокол, прилагођене шеме захтева и решавање проблема), погледајте [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Примери кода 

Примере кода за Microsoft Agent Framework можете пронаћи у овом репозиторијуму у фајловима `xx-python-agent-framework` и `xx-dotnet-agent-framework`.

## Имaтe ли још питања о Microsoft Agent Framework?

Придружите се [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге учеснике, присуствовали office hours и добили одговоре на питања о вашим AI агентима.
## Претходна лекција

[Memory for AI Agents](../13-agent-memory/README.md)

## Следећа лекција

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->