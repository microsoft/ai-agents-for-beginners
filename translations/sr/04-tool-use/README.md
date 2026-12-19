[![Како осмислити добре агенте вештачке интелигенције](../../../translated_images/sr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

# Образац дизајна за коришћење алата

Алати су занимљиви јер агентима вештачке интелигенције омогућавају шири спектар могућности. Уместо да агент има ограничен скуп радњи које може да обавља, додавањем алата он може да извршава широк спектар радњи. У овом поглављу ћемо размотрити образац дизајна за коришћење алата, који описује како агенти вештачке интелигенције могу да користе одређене алате за постизање својих циљева.

## Увод

У овој лекцији настојаћемо да одговоримо на следећа питања:

- Шта је образац дизајна за коришћење алата?
- У којим случајевима се може применити?
- Који су елементи/градивни блокови потребни за примену овог обрасца дизајна?
- Која посебна разматрања треба имати на уму при коришћењу обрасца дизајна за коришћење алата за изградњу поузданих агената вештачке интелигенције?

## Циљеви учења

По завршетку ове лекције моћи ћете да:

- Дефинишете образац дизајна за коришћење алата и његову сврху.
- Препознате случајеве у којима се може применити образац дизајна за коришћење алата.
- Разумете кључне елементе потребне за примену овог обрасца дизајна.
- Препознате шта треба узети у обзир да би се обезбедила поузданост агената вештачке интелигенције који користе овај образац дизајна.

## Шта је образац дизајна за коришћење алата?

Образац **дизајна за коришћење алата** усредсређен је на омогућавање LLM-овима да комуницирају са спољним алатима ради постизања одређених циљева. Алати су код који агент може да изврши да би обавио неке радње. Алат може бити једноставна функција, као што је калкулатор, или позив API-ја услуге треће стране, као што су услуге за проверу цена акција или временске прогнозе. У контексту агената вештачке интелигенције, алати су осмишљени тако да их агенти извршавају као одговор на **позиве функција које генерише модел**.

## У којим случајевима се може применити?

Агенти вештачке интелигенције могу да користе алате за обављање сложених задатака, преузимање информација или доношење одлука. Образац дизајна за коришћење алата често се примењује у ситуацијама које захтевају динамичку интеракцију са спољним системима, као што су базе података, веб-услуге или интерпретатори кода. Ова могућност је корисна у разним случајевима, укључујући:

- **Динамичко преузимање информација:** Агенти могу да упућују упите спољним API-јима или базама података како би преузели ажурне податке (нпр. упит SQLite базе података ради анализе података, преузимање цена акција или временских информација).
- **Извршавање и тумачење кода:** Агенти могу да извршавају код или скрипте за решавање математичких проблема, генерисање извештаја или обављање симулација.
- **Аутоматизација токова рада:** Аутоматизација понављајућих токова рада или токова са више корака интеграцијом алата као што су планери задатака, услуге е-поште или цевоводи података.
- **Корисничка подршка:** Агенти могу да комуницирају са CRM системима, платформама за праћење захтева или базама знања како би решили корисничке упите.
- **Генерисање и уређивање садржаја:** Агенти могу да користе алате као што су проверавачи граматике, сажимачи текста или алати за процену безбедности садржаја као помоћ при изради садржаја.

## Који су елементи/градивни блокови потребни за примену обрасца дизајна за коришћење алата?

Ови градивни блокови омогућавају агенту вештачке интелигенције да обавља широк спектар задатака. Размотримо кључне елементе потребне за примену обрасца дизајна за коришћење алата:

- **Шеме функција/алата**: Детаљне дефиниције доступних алата, укључујући назив функције, сврху, обавезне параметре и очекиване излазе. Ове шеме омогућавају LLM-у да разуме који су алати доступни и како да састави исправне захтеве.

- **Логика извршавања функција**: Одређује како и када се алати позивају на основу намере корисника и контекста разговора. То може да обухвата модуле за планирање, механизме за усмеравање или условне токове који динамички одређују коришћење алата.

- **Систем за обраду порука**: Компоненте које управљају током разговора између корисничких уноса, одговора LLM-а, позива алата и излаза алата.

- **Оквир за интеграцију алата**: Инфраструктура која повезује агента са разним алатима, било да су то једноставне функције или сложене спољне услуге.

- **Обрада грешака и валидација**: Механизми за обраду неуспелог извршавања алата, проверу параметара и управљање неочекиваним одговорима.

- **Управљање стањем**: Прати контекст разговора, претходне интеракције са алатима и трајне податке како би се обезбедила доследност током разговора са више размена.

Затим ћемо детаљније размотрити/позивање функција и алата.
 
### Позивање/функција и алата

Позивање функција је главни начин на који омогућавамо великим језичким моделима (LLM-овима) да комуницирају са алатима. Често ћете видети да се изрази „функција“ и „алат“ користе наизменично, јер су „функције“ (блокови кода за поновну употребу) које агенти користе за обављање задатака. Да би се код функције извршио, LLM мора да упореди захтев корисника са описом функције. У ту сврху се LLM-у шаље шема са описима свих доступних функција. LLM затим бира најприкладнију функцију за задатак и враћа њен назив и аргументе. Изабрана функција се позива, њен одговор се шаље назад LLM-у, који користи те информације да одговори на захтев корисника.

Да бисте као програмери применили позивање функција у агентима, биће вам потребно:

1. LLM модел који подржава позивање функција
2. Шема са описима функција
3. Код за сваку описану функцију

Илуструјмо поступак примером преузимања тренутног времена у неком граду:

1. **Иницијализујте LLM који подржава позивање функција:**

    Не подржавају сви модели позивање функција, па је важно проверити да ли га LLM који користите подржава.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> подржава позивање функција. За почетак можемо да покренемо OpenAI клијент за Azure OpenAI **Responses API** (стабилну `/openai/v1/` крајњу тачку — нису `api_version` потребни). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Направите шему функције**:

    Затим ћемо дефинисати JSON шему која садржи назив функције, опис њене намене и називе и описе параметара функције.
    Затим ћемо проследити ову шему претходно направљеном клијенту, заједно са захтевом корисника да пронађе време у Сан Франциску. Важно је напоменути да је резултат **позив алата,** а не **коначан** одговор на питање. Као што је раније поменуто, LLM враћа назив функције коју је изабрао за задатак и аргументе који ће јој бити прослеђени.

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

    Када LLM изабере функцију коју треба покренути, потребно је написати и извршити код који обавља задатак.
    Можемо да напишемо код за преузимање тренутног времена у Python-у. Такође ћемо морати да напишемо код за издвајање назива и аргумената из response_message како бисмо добили коначни резултат.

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

Позивање функција је кључно за већину, ако не и све обрасце дизајна за коришћење алата у агентима, али његова примена од нуле понекад може бити изазовна.
Као што смо научили у [лекцији 2](../../../02-explore-agentic-frameworks) оквири за агенте пружају унапред припремљене градивне блокове за примену коришћења алата.
 
## Примери коришћења алата са оквирима за агенте

Ево неколико примера примене обрасца дизајна за коришћење алата помоћу различитих оквира за агенте:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> је оквир отвореног кода за изградњу агената вештачке интелигенције. Поједностављује позивање функција тако што вам омогућава да дефинишете алате као Python функције помоћу декораторa `@tool` Оквир управља разменом порука између модела и вашег кода. Такође омогућава приступ унапред припремљеним алатима као што су File Search и Code Interpreter преко `FoundryChatClient`.

На следећем дијаграму је приказан поступак позивања функција помоћу Microsoft Agent Framework-а:

![позивање функција](../../../translated_images/sr/functioncalling-diagram.a84006fc287f6014.webp)

У оквиру Microsoft Agent Framework-а алати се дефинишу као функције са декоратором. Можемо да претворимо `get_current_time` функцију коју смо раније видели у алат помоћу `@tool` декораторa. Оквир ће аутоматски серијализовати функцију и њене параметре, стварајући шему за слање LLM-у.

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

Алати не морају бити функције у вашем коду. Сервер који подржава протокол Model Context Protocol (MCP, обрађен у [лекцији 11](../11-agentic-protocols/README.md)) објављује своје алате заједно са њиховим шемама, а оквир их може учитати на исти начин на који серијализује функцију са декоратором. `MCPStreamableHTTPTool` повезује се са таквим сервером преко HTTP-а, чита шеме алата и нуди их моделу поред локалних алата.

У примеру испод користи се сервер за веб-претрагу који хостује <a href="https://keenable.ai" target="_blank">Keenable</a>. Бесплатан је за коришћење и не захтева налог нити API кључ (број захтева је ограничен по IP адреси), па су вам потребни само акредитиви за ваш модел. Као и код сваког удаљеног алата, упити које модел састави шаљу се том серверу.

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

Сервер нуди два алата, `search_web_pages` и `fetch_page_content`. Када питање захтева актуелне информације, модел позива `search_web_pages`, добија називе, URL адресе и исечке текста, а затим на основу њих саставља одговор — исти поступак као у `get_current_time` примеру изнад.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) је управљана услуга, а не други оквир за агенте. Важно је где се алат извршава: Foundry извршава хостоване алате као што је Code Interpreter, док ваша апликација мора да изврши позив прилагођене функције и врати њен резултат. Разговор може да чува историју између размена; класични API за покретање нити/није потребан.

Замислите аналитичара продаје у компанији Contoso. Локална функција могла би да преузме овлашћене податке о продаји. Затим би хостовани алат могао да анализира те податке без извршавања кода који је генерисао модел на аналитичаревој радној станици.

![Agentic Service у пракси](../../../translated_images/sr/agent-service-in-action.34fb465c9a84659e.webp)

Следећи пример издваја корак анализе користећи синтетичке податке. Он директно позива Responses API пројекта, без креирања трајног агента. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) захтева подржани модел и регион и може да подразумева посебну накнаду за контејнер. Он **није** неопходан за свеску ове лекције.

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

## Која посебна разматрања треба имати на уму при коришћењу обрасца дизајна за коришћење алата за изградњу поузданих агената вештачке интелигенције?

Честа брига у вези са SQL упитима које LLM-ови динамички генеришу јесте безбедност, нарочито ризик од SQL инјекције или злонамерних радњи, као што су брисање или мењање базе података. Иако су ове бриге оправдане, могу се ефикасно ублажити правилним подешавањем дозвола за приступ бази података. Код већине база података то подразумева подешавање базе у режим само за читање. За услуге база података као што су PostgreSQL или Azure SQL, апликацији треба доделити улогу (SELECT) само за читање.

Покретање апликације у безбедном окружењу пружа додатну заштиту. У предузећима се подаци обично издвајају из оперативних система и трансформишу у базу података или складиште података доступно само за читање, са шемом једноставном за коришћење. Овај приступ обезбеђује сигурност података, оптималне перформансе и приступачност, као и ограничен приступ апликације само за читање.

## Примери кода

Довршите подешавање [свеске за Foundry](../00-course-setup/README.md#verify-your-setup). Python свеска користи локалне функције алата; није јој потребан удаљени сервер алата нити API кључ модела.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Имате још питања о обрасцима дизајна за коришћење алата?

Придружите се серверу [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) и упознајте друге полазнике, присуствујте терминима за консултације и добијте одговоре на питања о агентима вештачке интелигенције.

## Додатни ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Радионица Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Радионица за вишеагентни систем Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Преглед оквира Microsoft Agent Framework</a>

## Тестирање агента (Опционално)

Када научите како да примените агенте у [лекцији 16](../16-deploying-scalable-agents/README.md), можете да обавите основно тестирање агента из ове лекције и проверите да ли `TravelToolAgent` (и даље позива своје алате и одговара) помоћу [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Погледајте [`tests/README.md`](../tests/README.md) како да га покренете.

## Претходна лекција

[Разумевање образаца дизајна за агенте](../03-agentic-design-patterns/README.md)

## Следећа лекција

[Агентски RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->