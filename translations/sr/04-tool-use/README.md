[![Како дизајнирати добре AI агенте](../../../translated_images/sr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

# Образац дизајна за коришћење алата

Алати су занимљиви јер AI агентима омогућавају шири спектар могућности. Уместо да агент има ограничен скуп радњи које може да обави, додавањем алата агент сада може да обавља широк спектар радњи. У овом поглављу ћемо погледати образац дизајна за коришћење алата, који описује како AI агенти могу да користе одређене алате да би постигли своје циљеве.

## Увод

У овој лекцији тражимо одговоре на следећа питања:

- Шта је образац дизајна за коришћење алата?
- За које случајеве употребе се може применити?
- Који елементи/градивни блокови су потребни за примену овог обрасца дизајна?
- Шта треба посебно узети у обзир при коришћењу обрасца дизајна за коришћење алата ради изградње поузданих AI агената?

## Циљеви учења

Након што завршите ову лекцију, моћи ћете да:

- Дефинишете образац дизајна за коришћење алата и његову сврху.
- Препознате случајеве употребе за које је применљив образац дизајна за коришћење алата.
- Разумете кључне елементе потребне за примену овог обрасца дизајна.
- Препознате шта треба узети у обзир да би се обезбедила поузданост AI агената који користе овај образац дизајна.

## Шта је образац дизајна за коришћење алата?

Образац **дизајна за коришћење алата** усмерен је на то да LLM-овима омогући интеракцију са спољним алатима ради постизања одређених циљева. Алати су код који агент може да изврши да би обавио радње. Алат може бити једноставна функција, попут калкулатора, или позив API-ју услуге треће стране, попут услуге за проверу цена акција или временске прогнозе. У контексту AI агената, алати су осмишљени тако да их агенти извршавају као одговор на **позиве функција које генерише модел**.

## За које случајеве употребе се може применити?

AI агенти могу да користе алате за обављање сложених задатака, проналажење информација или доношење одлука. Образац дизајна за коришћење алата често се примењује у ситуацијама које захтевају динамичку интеракцију са спољним системима, као што су базе података, веб-услуге или интерпретатори кода. Ова могућност је корисна у бројним различитим случајевима употребе, укључујући:

- **Динамичко проналажење информација:** Агенти могу да упућују упите спољним API-јима или базама података да би преузели ажурне податке (нпр. упит ка SQLite бази података ради анализе података, преузимање цена акција или временских информација).
- **Извршавање и тумачење кода:** Агенти могу да извршавају код или скрипте ради решавања математичких проблема, генерисања извештаја или спровођења симулација.
- **Аутоматизација токова рада:** Аутоматизовање понављајућих токова рада или токова са више корака интеграцијом алата као што су планери задатака, услуге е-поште или цевоводи података.
- **Корисничка подршка:** Агенти могу да комуницирају са CRM системима, платформама за тикете или базама знања да би решили упите корисника.
- **Креирање и уређивање садржаја:** Агенти могу да користе алате као што су проверавачи граматике, сажимачи текста или алати за процену безбедности садржаја ради помоћи у задацима креирања садржаја.

## Који су елементи/градивни блокови потребни за примену обрасца дизајна за коришћење алата?

Ови градивни блокови омогућавају AI агенту да обавља широк спектар задатака. Погледајмо кључне елементе потребне за примену обрасца дизајна за коришћење алата:

- **Функције/и шеме алата**: Детаљне дефиниције доступних алата, укључујући назив функције, сврху, обавезне параметре и очекиване излазе. Ове шеме омогућавају LLM-у да разуме који су алати доступни и како да састави исправне захтеве.

- **Логика извршавања функција**: Одређује како и када се алати позивају на основу намере корисника и контекста разговора. То може да обухвати модуле за планирање, механизме за усмеравање или условне токове који динамички одређују коришћење алата.

- **Систем за обраду порука**: Компоненте које управљају током разговора између корисничких уноса, одговора LLM-а, позива алата и излаза алата.

- **Оквир за интеграцију алата**: Инфраструктура која повезује агента са различитим алатима, било да су то једноставне функције или сложене спољне услуге.

- **Обрада грешака и валидација**: Механизми за обраду неуспелог извршавања алата, валидацију параметара и управљање неочекиваним одговорима.

- **Управљање стањем**: Прати контекст разговора, претходне интеракције са алатима и трајне податке да би се обезбедила доследност током разговора са више размена.

Затим ћемо детаљније погледати/позивање функција и алата.
 
### Позивање/функција и алата

Позивање функција је основни начин на који омогућавамо великим језичким моделима (LLM-овима) да комуницирају са алатима. Често ћете видети да се изрази „функција“ и „алат“ користе наизменично, јер су „функције“ (блокови кода који могу поново да се користе) „алати“ које агенти користе за обављање задатака. Да би се код функције извршио, LLM мора да упореди захтев корисника са описом функције. Да би то урадио, LLM-у се шаље шема која садржи описе свих доступних функција. LLM затим бира најприкладнију функцију за задатак и враћа њен назив и аргументе. Изабрана функција се позива, њен одговор се шаље назад LLM-у, који те информације користи да одговори на захтев корисника.

Да би програмери применили позивање функција за агенте, потребно је следеће:

1. LLM модел који подржава позивање функција
2. Шема која садржи описе функција
3. Код за сваку описану функцију

Размотримо пример добијања тренутног времена у неком граду:

1. **Иницијализујте LLM који подржава позивање функција:**

    Не подржавају сви модели позивање функција, па је важно да проверите да ли га подржава LLM који користите.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> подржава позивање функција. За почетак можемо да иницијализујемо OpenAI клијент за Azure OpenAI **Responses API** (стабилну `/openai/v1/` крајњу тачку — без `api_version` који су потребни). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Креирајте шему функције**:

    Затим ћемо дефинисати JSON шему која садржи назив функције, опис онога што функција ради и називе и описе параметара функције.
    Потом ћемо проследити ову шему претходно креираном клијенту, заједно са захтевом корисника да пронађе време у Сан Франциску. Важно је напоменути да се враћа **позив алата,** а **не** коначан одговор на питање. Као што је раније поменуто, LLM враћа назив функције коју је изабрао за задатак и аргументе који ће јој бити прослеђени.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Код функције потребан за обављање задатка:**

    Када LLM изабере функцију коју треба покренути, треба применити и извршити код који обавља задатак.
    Можемо да применимо код за добијање тренутног времена у Python-у. Такође ћемо морати да напишемо код за издвајање назива и аргумената из response_message да бисмо добили коначни резултат.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Позивање функција је у сржи већине, ако не и свих, дизајна коришћења алата у агентима, али понекад може бити изазовно применити га од нуле.
Као што смо научили у [лекцији 2](../../../02-explore-agentic-frameworks) агентски оквири пружају нам унапред припремљене градивне блокове за примену коришћења алата.
 
## Примери коришћења алата са агентским оквирима

Ево неколико примера примене обрасца дизајна за коришћење алата помоћу различитих агентских оквира:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> је AI оквир отвореног кода за прављење AI агената. Поједностављује позивање функција тако што вам омогућава да дефинишете алате као Python функције са `@tool` декоратором. Оквир управља двосмерном комуникацијом између модела и вашег кода. Такође омогућава приступ унапред припремљеним алатима, као што су File Search и Code Interpreter, преко `FoundryChatClient`.

Следећи дијаграм илуструје поступак позивања функција помоћу Microsoft Agent Framework-а:

![позивање функција](../../../translated_images/sr/functioncalling-diagram.a84006fc287f6014.webp)

У Microsoft Agent Framework-у алати се дефинишу као функције са декораторима. Можемо да претворимо `get_current_time` функцију коју смо раније видели у алат помоћу `@tool` декоратора. Оквир ће аутоматски серијализовати функцију и њене параметре, креирајући шему за слање LLM-у.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Алати са MCP сервера

Алати не морају да буду функције у вашем коду. Сервер који подржава протокол Model Context Protocol (MCP, обрађен у [лекцији 11](../11-agentic-protocols/README.md)) објављује своје алате заједно са њиховим шемама, а оквир може да их учита на исти начин на који серијализује функцију са декоратором. `MCPStreamableHTTPTool` повезује се са таквим сервером преко HTTP-а, чита шеме алата и нуди их моделу поред свих локалних алата.

Пример у наставку користи сервер за веб-претраживање чији је домаћин <a href="https://keenable.ai" target="_blank">Keenable</a>. Бесплатан је за коришћење и не захтева налог нити API кључ (број захтева је ограничен по IP адреси), па су једини акредитиви који су вам потребни они за ваш модел. Као и код сваког удаљеног алата, упити које модел састави шаљу се том серверу.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Сервер објављује два алата, `search_web_pages` и `fetch_page_content`. Када је за питање потребна актуелна информација, модел позива `search_web_pages`, добија наслове, URL адресе и исечке текста и на основу њих саставља одговор, истим поступком као у `get_current_time` примеру изнад.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) је управљана услуга, а не други агентски оквир. Важно је где се алат извршава: Foundry извршава хостоване алате као што је Code Interpreter, док ваша апликација мора да изврши позив прилагођене функције и врати њен резултат. Разговор може да чува историју између размена; класични API за/покретање нити није потребан.

Замислите аналитичара продаје у компанији Contoso. Локална функција могла би да преузме одобрене податке о продаји. Хостовани алат би затим могао да анализира те податке без покретања кода који је генерисао модел на радној станици аналитичара.

![Agentic Service на делу](../../../translated_images/sr/agent-service-in-action.34fb465c9a84659e.webp)

Следећи пример издваја корак анализе користећи синтетичке податке. Он директно позива Responses API пројекта, без креирања трајног агента. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) захтева подржан модел и регион и може да изазове посебну накнаду за контејнер. Он **није** неопходан за бележницу ове лекције.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Шта треба посебно узети у обзир при коришћењу обрасца дизајна за коришћење алата ради изградње поузданих AI агената?

Честа забринутост у вези са SQL-ом који LLM-ови динамички генеришу јесте безбедност, нарочито ризик од SQL инјекције или злонамерних радњи, попут брисања или неовлашћеног мењања базе података. Иако су ове забринутости оправдане, могу се ефикасно ублажити правилним подешавањем дозвола за приступ бази података. За већину база података то подразумева конфигурисање базе података у режиму само за читање. За услуге база података као што су PostgreSQL или Azure SQL, апликацији треба доделити улогу (SELECT) .

Покретање апликације у безбедном окружењу додатно побољшава заштиту. У предузећима се подаци обично издвајају из оперативних система и трансформишу у базу података или складиште података доступно само за читање, са шемом једноставном за коришћење. Овакав приступ обезбеђује да су подаци безбедни и оптимизовани за перформансе и доступност, а да апликација има ограничен приступ само за читање.

## Примери кода

Завршите [подешавање Foundry бележнице](../00-course-setup/README.md#verify-your-setup). Python бележница користи локалне функције алата; нису јој потребни удаљени сервер алата нити API кључ за модел.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Имате још питања о обрасцима дизајна за коришћење алата?

Придружите се серверу [Microsoft Foundry на Discord-у](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге полазнике, присуствовали терминима за консултације и добили одговоре на питања о AI агентима.

## Додатни ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Радионица Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Радионица Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Преглед Microsoft Agent Framework-а</a>

## Брза провера овог агента (Опционо)

Након што научите како да примените агенте у [лекцији 16](../16-deploying-scalable-agents/README.md), можете брзо да проверите да ли овај агент из лекције `TravelToolAgent` (и даље позива своје алате и одговара?) помоћу [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Погледајте [`tests/README.md`](../tests/README.md) како да га покренете.

## Претходна лекција

[Разумевање агентских образаца дизајна](../03-agentic-design-patterns/README.md)

## Следећа лекција

[Агентски RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->