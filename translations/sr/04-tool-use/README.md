[![Како дизајнирати добре АИ агенте](../../../translated_images/sr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

# Образац дизајна за коришћење алата

Алати су занимљиви јер омогућавају АИ агентима шире могућности. Уместо да агент има ограничен скуп радњи које може да изврши, додавањем алата агент сада може да изврши широк спектар радњи. У овом поглављу ћемо разгледати образац дизајна за коришћење алата, који описује како АИ агенти могу да користе одређене алате да постигну своје циљеве.

## Увод

У овој лекцији покушавамо да одговоримо на следећа питања:

- Шта је образац дизајна за коришћење алата?
- За које случајеве коришћења се може применити?
- Који су елементи/грађевни блокови неопходни за имплементацију овог образца дизајна?
- Који су посебни аспекти за коришћење Обрасца дизајна за коришћење алата у изградњи поузданих АИ агената?

## Циљеви учења

Након завршетка ове лекције, моћи ћете да:

- Дефинишете образац дизајна за коришћење алата и његову сврху.
- Препознате случајеве коришћења у којима се овај образац може применити.
- Разумете кључне елементе потребне за имплементацију образца дизајна.
- Приметите аспекте који осигуравају поузданост АИ агената који користе овај образац.

## Шта је Образац дизајна за коришћење алата?

**Образац дизајна за коришћење алата** фокусира се на давање ЛЛМ-овима способности да комуницирају са спољним алатима како би постигли одређене циљеве. Алати су код који агент може да изврши да би обавио радње. Алат може бити једноставна функција као што је калкулатор, или позив АПИ-ју треће стране као што су преглед цена акција или временске прогнозе. У контексту АИ агената, алати су дизајнирани да се извршавају од стране агената као реакција на **функцијске позиве генерисане моделом**.

## За које случајеве коришћења се може применити?

АИ агенти могу користити алате да обаве сложене задатке, прикупе информације или донесу одлуке. Образац дизајна за коришћење алата често се користи у сценаријима који захтевају динамичку интеракцију са спољним системима, као што су базе података, веб сервисе или тумачеве кода. Ова способност је корисна за разне случајеве коришћења укључујући:

- **Динамично прикупљање информација:** Агенти могу упитати спољне АПИ-је или базе података да преузму најновије податке (нпр. упит у SQLite базу података за анализу, преузимање цена акција или информација о времену).
- **Извршавање и тумачење кода:** Агенти могу да извршавају код или скрипте да реше математичке задатке, генеришу извештаје или обављају симулације.
- **Аутоматизација радних процеса:** Аутоматизација понављајућих или вишестепених радних токова интеграцијом алата као што су планери задатака, е-маил сервисе или цевовода података.
- **Корисничка подршка:** Агенти могу комуницирати са ЦРМ системима, платформама за тикете или базама знања да реше корисничке упите.
- **Генерисање и уређење садржаја:** Агенти могу користити алате као што су провера правописа, сумирање текста или процена безбедности садржаја да помогну у задацима креирања садржаја.

## Који су елементи/грађевни блокови неопходни за имплементацију образца дизајна за коришћење алата?

Ови грађевни блокови омогућавају АИ агенту да обави широк спектар задатака. Погледајмо кључне елементе потребне за имплементацију Обрасца дизајна за коришћење алата:

- **Схеме функција/алата**: Детаљни описи доступних алата, укључујући име функције, сврху, потребне параметре и очекиване излазе. Ове шеме омогућавају ЛЛМ-у да разуме који алати су доступни и како да конструише важеће захтеве.

- **Логика извршења функције**: Управља како и када се алати позивају на основу намере корисника и контекста разговора. Ово може укључивати модуле планирања, механизме усмеравања или условне токове који динамички одређују коришћење алата.

- **Систем управљања порукама**: Компоненте које управљају током разговора између корисничких уноса, ЛЛМ одговора, позива алата и одговора алата.

- **Фрејмворк интеграције алата**: Инфраструктура која повезује агента са различитим алатима, било да су то једноставне функције или сложени спољни сервиси.

- **Обрада грешака и валидација**: Механизми за руковање неуспесима у извршавању алата, валидацији параметара и управљању неочекиваним одговорима.

- **Управљање стањем**: Праћење контекста разговора, претходних интеракција са алатима и трајних података ради осигурања конзистентности током више корака разговора.

Затим ћемо детаљније разгледати Позив функција/алата.
 
### Позив функције/алата

Позив функције је главни начин на који омогућавамо ЛЛМ-овима да сарађују са алатима. Често ћете видети да се 'Функција' и 'Алата' користе наизменично јер су 'функције' (блокови поново употребљивог кода) 'алати' које агенти користе да извршавају задатке. Да би се позвао код функције, ЛЛМ мора упоредити захтев корисника са описом функције. Да би то урадио, ЛЛМ-у се шаље шема која садржи опис свих расположивих функција. ЛЛМ затим одабира најприкладнију функцију за задатак и враћа њено име и аргументе. Одабрана функција се позива, њен одговор се шаље назад ЛЛМ-у, који користи те информације да одговори на кориснички захтев.

Да би програмери имплементирали позив функција за агенте, биће вам потребно:

1. ЛЛМ модел који подржава позив функција
2. Шема која садржи описа функција
3. Код за сваку описану функцију

Употријебимо пример добијања тренутног времена у неком граду да илуструјемо:

1. **Иницијализујте ЛЛМ који подржава позив функција:**

    Не подржавају сви модели позивање функција, тако да је важно проверити да ли LLM који користите то подржава.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> подржава позивање функција. Можемо почети иницијализацијом OpenAI клијента према Azure OpenAI **Responses API** (стабилна `/openai/v1/` крајња тачка — `api_version` није потребан). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Креирање шеме функције**:

    Следеће ћемо дефинисати JSON шему која садржи име функције, опис шта та функција ради и имена и описе параметара функције.
    Затим ћемо ову шему проследити клијенту који је раније креиран, заједно са корисничким захтевом да пронађе време у Сан Франциску. Важно је напоменути да се као резултат добија **позив алата**, **не** коначан одговор на питање. Као што је раније наведено, LLM враћа име функције коју је одабрао за задатак и аргументе који ће јој бити прослеђени.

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
  
1. **Код функције потребан за извршење задатка:**

    Сада када је LLM изабрао која функција треба да се покрене, потребно је имплементирати и извршити код који обавља задатак.
    Можемо имплементирати код за добијање тренутног времена у Пајтону. Такође ћемо морати написати код за екстракцију имена и аргумената из response_message да бисмо добили коначан резултат.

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

Позивање функција је у сржи већине, ако не и свих дизајна за коришћење алата агената, али њено имплементирање од нуле понекад може бити изазовно.
Као што смо научили у [Лекцији 2](../../../02-explore-agentic-frameworks), агентски оквири нам пружају унапред направљене грађевинске блокове за имплементацију коришћења алата.
 
## Примери коришћења алата са агентским оквирима

Ево неких примера како можете имплементирати дизајн коришћења алата користећи различите агентске оквире:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> је опен-сорс AI оквир за прављење AI агената. Поступак коришћења позивања функција поједностављује тако што вам омогућава да дефинришете алате као Пајтон функције са `@tool` декоратером. Оквир обрађује комуникацију између модела и вашег кода. Такође пружа приступ унапред направљеним алатима као што су Претрага фајлова и Тумач кода преко `FoundryChatClient`.

Следећа дијаграм илуструје процес позивања функција у Microsoft Agent Framework-у:

![function calling](../../../translated_images/sr/functioncalling-diagram.a84006fc287f6014.webp)

У Microsoft Agent Framework-у, алати се дефинишу као декорисане функције. Можемо претворити функцију `get_current_time` коју смо раније видели у алат користећи `@tool` декоратер. Оквир ће аутоматски серијализовати функцију и њене параметре, креирајући шему за слање LLM-у.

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

Алати не морају бити функције у вашем сопственом коду. Сервер који говори Model Context Protocol (MCP, обрађено у [Lesson 11](../11-agentic-protocols/README.md)) објављује своје алате заједно са њиховим шемама, а оквир може да их учита на исти начин на који серијализује декорисану функцију. `MCPStreamableHTTPTool` се повезује на такав сервер преко HTTP-а, чита шеме алата и нуди их моделу поред било каквих локалних алата.

Испод је пример који користи сервер за претрагу веба хостиран од стране <a href="https://keenable.ai" target="_blank">Keenable</a>. Бесплатан је за коришћење без налога или API кључа (захтеви су ограничени по броју по IP-у), тако да су једини креденцијали који су вам потребни они за ваш модел. Као и код било ког удаљеног алата, упити које модел пише шаљу се том серверу.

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

Сервер објављује два алата, `search_web_pages` и `fetch_page_content`. Када је потребна актуелна информација, модел позива `search_web_pages`, добија наслове, URL-ове и делове текста, и пише свој одговор из њих, у истој петљи као у примеру `get_current_time` изнад.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> је новији агенцијски оквир дизајниран да омогући програмерима сигурно креирање, развијање и скалирање висококвалитетних и проширивих AI агената без потребе да управљају базним рачунарским и складишним ресурсима. Посебно је користан за предузећа јер је то у потпуности управљана услуга са безбедношћу предузећа.

У поређењу са развојем директно помоћу LLM API, Microsoft Foundry Agent Service пружа неке предности, укључујући:

- Аутоматско позивање алата – нема потребе за парсирањем позива алата, позивањем алата и обрадом одговора; све ово се сада ради на серверу
- Сигурно управљани подаци – уместо да управљате својим стањем разговора, можете се ослонити на теме да складиште све потребне информације
- Алати спремни за употребу – Алати које можете користити за интеракцију са вашим изворима података, као што су Bing, Azure AI Search и Azure Functions.

Алати доступни у Microsoft Foundry Agent Service могу се поделити у две категорије:

1. Алати за знање:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Основање са Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">Претрага датотека</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Акциони алати:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Познавање функција</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Интерпретер кода</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">Алати дефинисани OpenAPI-јем</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

Agent Service нам омогућава да користимо ове алате заједно као `toolset`. Такође користи `threads` који прати историју порука из одређеног разговора.

Замислите да сте продајни агент у компанији која се зове Contoso. Желите да развијете конверзацијског агента који може одговарати на питања о вашим продајним подацима.

Следећа слика илуструје како можете користити Microsoft Foundry Agent Service за анализу ваших продајних података:

![Agentic Service In Action](../../../translated_images/sr/agent-service-in-action.34fb465c9a84659e.webp)

Да бисмо користили било који од ових алата са сервисом можемо креирати клијента и дефинисати алат или скуп алата. Да бисмо то практично имплементирали, можемо користити следећи Python код. LLM ће моћи да погледа сет алата и одлучи да ли ће користити кориснички креирану функцију, `fetch_sales_data_using_sqlite_query`, или унапред направљени Code Interpreter у зависности од захтева корисника.

```python 
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from fetch_sales_data_functions import fetch_sales_data_using_sqlite_query # fetch_sales_data_using_sqlite_query function which can be found in a fetch_sales_data_functions.py file.
from azure.ai.projects.models import ToolSet, FunctionTool, CodeInterpreterTool

project_client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str=os.environ["PROJECT_CONNECTION_STRING"],
)

# Initialize toolset
toolset = ToolSet()

# Initialize function calling agent with the fetch_sales_data_using_sqlite_query function and adding it to the toolset
fetch_data_function = FunctionTool(fetch_sales_data_using_sqlite_query)
toolset.add(fetch_data_function)

# Initialize Code Interpreter tool and adding it to the toolset. 
code_interpreter = CodeInterpreterTool()
toolset.add(code_interpreter)

agent = project_client.agents.create_agent(
    model="gpt-5-mini", name="my-agent", instructions="You are helpful agent", 
    toolset=toolset
)
```

## Који су посебни аспекти за коришћење Tool Use Design Pattern да се изграде поуздани AI агенти?

Уобичајена забринутост у вези са SQL упитима који се динамички генеришу од стране LLM-ова је безбедност, нарочито ризик од SQL инјекције или злонамерних радњи, као што је брисање или манипулација базом података. Иако су ове забринутости валидне, могу се ефикасно ублажити правилним подешавањем дозвола за приступ бази података. За већину база података то подразумева конфигурисање базе као само за читање. За базе података као што су PostgreSQL или Azure SQL, апликацији треба доделити улогу само за читање (SELECT).

Покретање апликације у безбедном окружењу додатно повећава заштиту. У ентерпрајз сценаријима, подаци се обично извлаче и трансформишу из оперативних система у базу података само за читање или у дата ворехаус са пријатном шемом. Овај приступ осигурава да подаци буду безбедни, оптимизовани за перформансе и приступачност, и да апликација има ограничен, само за читање, приступ.

## Примери кодова

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Имате још питања о Tool Use Design Patterns?

Придружите се [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) да упознате друге учеснике, присуствујете радним часовима и добијете одговоре на питања о AI агентима.

## Додатни ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Радионца са више агената Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Преглед Microsoft Agent Framework</a>

## Тестирање овог агента (опционо)

Након што научите да распоређујете агенте у [Lesson 16](../16-deploying-scalable-agents/README.md), можете да тестирајте дим ове лекције `TravelToolAgent` (да ли и даље позива своје алате и одговара?) помоћу [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Погледајте [`tests/README.md`](../tests/README.md) за упутство како да га покренете.

## Претходна лекција

[Разумевање агентских дизајнерских шаблона](../03-agentic-design-patterns/README.md)

## Следећа лекција

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->