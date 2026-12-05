[![Истраживање AI агентних оквира](../../../translated_images/sr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Кликните слику изнад да гледате видео о овој лекцији)_

# Истражите AI агентне оквире

AI агентни оквири су софтверске платформе дизајниране да поједноставе креирање, примењивање и управљање AI агентима. Ови оквири пружају развојним програмерима унапред изграђене компоненте, апстракције и алате који олакшавају развој сложених AI система.

Ови оквири помажу програмерима да се фокусирају на јединствене аспекте својих апликација пружајући стандардизоване приступе за уобичајене изазове у развоју AI агената. Побољшавају скалабилност, приступачност и ефикасност у изградњи AI система.

## Увод

Ова лекција ће обрадити:

- Шта су AI агентни оквири и шта омогућавају програмерима да постигну?
- Како тимови могу користити ове оквире за брзо прототиписање, итерацију и унапређење способности свог агента?
- Које су разлике између оквира и алата које је креирао Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> и <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Могу ли интегрисати своје постојеће Azure екосистем алате директно или ми требају самостална решења?
- Шта је Microsoft Foundry Agent Service и како ми то помаже?
- Који Microsoft агентни типови одговарају вашим потребама и како Microsoft Copilot harness (preview) мења runtime?

## Циљеви учења

Циљеви ове лекције су да вам помогну да разумете:

- Улогу AI агентних оквира у развоју AI.
- Како искористити AI агентне оквире за изградњу интелигентних агената.
- Кључне могућности које омогућавају AI агентни оквири.
- Разлике између Microsoft Agent Framework и Microsoft Foundry Agent Service.
- Како одабрати Microsoft агентне типове по власништву оркестрације и runtime и разликовати агентни тип од Microsoft Copilot harness (preview).

## Шта су AI агентни оквири и шта омогућавају програмерима да раде?

Традиционални AI оквири могу вам помоћи да интегришете AI у своје апликације и учините их бољим на следеће начине:

- **Персонализација**: AI може анализирати понашање корисника и преференције како би пружио персонализоване препоруке, садржаје и искуства.
Пример: Стриминг сервис као што је Netflix користи AI за предлагање филмова и емисија на основу историје гледања, побољшавајући ангажовање и задовољство корисника.
- **Аутоматизација и ефикасност**: AI може аутоматизовати понављајуће задатке, поједноставити радне токове и побољшати оперативну ефикасност.
Пример: Апликације за кориснички сервис користе AI покретане четботове за руковање уобичајеним упитима, смањујући време одговора и ослобађајући људске агенте за сложенија питања.
- **Побољшано корисничко искуство**: AI може унапредити укупно корисничко искуство пружајући интелигентне функције као што су препознавање гласа, обрада природног језика и предиктивни текст.
Пример: Виртуелни асистенти као што су Siri и Google Assistant користе AI да разумеју и одговарају на гласовне команде, олакшавајући корисничку интеракцију са уређајима.

### Све то звучи сјајно, зар не, па зашто нам онда треба AI агентни оквир?

AI агентни оквири представљају нешто више од обичних AI оквира. Они су дизајнирани за омогућавање креирања интелигентних агената који могу комуницирати са корисницима, другим агентима и окружењем да би постигли специфичне циљеве. Ови агенти могу показивати аутономно понашање, доносити одлуке и прилагођавати се променљивим условима. Погледајмо неке кључне могућности које омогућавају AI агентни оквири:

- **Сарадња и координација агената**: Омогућавају креирање више AI агената који могу радити заједно, комуницирати и координирати за решавање сложених задатака.
- **Аутоматизација и управљање задацима**: Пружају механизме за аутоматизацију вишестепених радних токова, делегирање задатака и динамичко управљање задацима међу агентима.
- **Контекстуално разумевање и прилагођавање**: Опремају агенте способношћу да разумеју контекст, прилагођавају се променљивим окружењима и доносе одлуке на основу информација у реалном времену.

Дакле, у резимеу, агенти вам омогућавају да радите више, да подигнете аутоматизацију на виши ниво, да креирате интелигентније системе који се могу прилагођавати и учити из свог окружења.

## Како брзо прототипизирати, итератирати и унапредити способности агента?

Ово је динамично подручје, али постоје неке заједничке ствари код већине AI агентних оквира које могу помоћи у брзом прототиписању и итерацији, наиме модуларне компоненте, сараднички алати и учење у реалном времену. Хајде да погледамо те аспекте:

- **Користите модуларне компоненте**: AI SDK-ови нуде унапред изграђене компоненте као што су AI и меморијски конектори, позивање функција коришћењем природног језика или код плугина, шаблоне упита и још много тога.
- **Искористите сарадничке алате**: Дизајнирајте агенте са специфичним улогама и задацима, омогућавајући им да тестирају и усавршавају сарадничке радне токове.
- **Учите у реалном времену**: Имплементирајте повратне петље где агенти уче из интеракција и динамички прилагођавају своје понашање.

### Користите модуларне компоненте

SDK-ови као што је Microsoft Agent Framework нуде унапред изграђене компоненте као што су AI конектори, дефиниције алата и управљање агентима.

**Како тимови могу користити ово**: Тимови могу брзо саставити ове компоненте да креирају функционалан прототип без почињања од нуле, што омогућава брзо експериментисање и итерацију.

**Како то функционише у пракси**: Можете користити унапред изграђени парсер за издвајање информација из корисничког улаза, меморијски модул за чување и преузимање података и генератор упита за интеракцију са корисницима, све без потребе да градите ове компоненте од нуле.

**Пример кода**. Погледајмо пример како можете користити Microsoft Agent Framework са `FoundryChatClient` да модел одговара на корисничке улазне податке позивом алата:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Што се може видети из овог примера је како можете искористити унапред изграђени парсер за издвајање кључних информација из корисничког улаза као што су порекло, одредиште и датум захтева за резервацију лета. Овај модулски приступ вам омогућава да се фокусирате на логичку високу структуру.

### Искористите сарадничке алате

Оквири као што је Microsoft Agent Framework олакшавају креирање више агената који могу заједно радити.

**Како тимови могу користити ово**: Тимови могу дизајнирати агенте са специфичним улогама и задацима, омогућавајући им да тестирају и усавршавају сарадничке радне токове и унапреде укупну ефикасност система.

**Како то функционише у пракси**: Можете креирати тим агената где сваки агент има специјализовану функцију, као што су преузимање података, анализа или доношење одлука. Ови агенти могу комуницирати и делити информације за постизање заједничког циља, као што је одговор на кориснички упит или завршетак задатка.

**Пример кода (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Што видите у претходном коду је како можете креирати задатак у којем више агената ради заједно на анализи података. Сваки агент обавља специфичну функцију, а задатак се извршава координацијом агената да се постигне жељени резултат. Креирањем посвећених агената са специјализованим улогама, можете побољшати ефикасност и перформансе задатка.

### Учите у реалном времену

Напредни оквири пружају могућности за разумевање и прилагођавање контекста у реалном времену.

**Како тимови могу користити ово**: Тимови могу имплементирати повратне петље у којима агенти уче из интеракција и динамички прилагођавају своје понашање, што води ка континуираном унапређењу и усавршавању способности.

**Како то функционише у пракси**: Агенти могу анализирати корисничке повратне информације, податке о околини и резултате задатака да би ажурирали своју базу знања, прилагодили алгоритме доношења одлука и побољшали перформансе током времена. Овај итеративни процес учења омогућава агентима да се прилагођавају променљивим условима и корисничким преференцама, побољшавајући укупну ефикасност система.

## Које су разлике између Microsoft Agent Framework и Microsoft Foundry Agent Service?

Постоји више начина да се упореде ови приступи, али хајде да погледамо неке кључне разлике у погледу њиховог дизајна, могућности и циљних случајева употребе:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework пружа поједностављени SDK за изградњу AI агената користећи `FoundryChatClient`. Омогућава програмерима да креирају агенте који користе Azure OpenAI моделе са уграђеним позивима алата, управљањем разговором и безбедношћу на нивоу предузећа преко Azure идентитета.

**Случајеви употребе**: Изградња AI агената спремних за производњу са коришћењем алата, вишефазним радним токовима и сценаријима интеграције у предузећу.

Ево неколико важних основних концепата Microsoft Agent Framework:

- **Агенти**. Агент се креира преко `FoundryChatClient` и конфигурише са именом, упутствима и алатима. Агент може:
  - **Обрађивати поруке корисника** и генерисати одговоре коришћењем Azure OpenAI модела.
  - **Аутоматски позивати алате** на основу контекста разговора.
  - **Одржавати стање разговора** кроз више интеракција.

  Ево исечка кода који показује како се креира агент:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Алате**. Оквир подржава дефинисање алата као Python функција које агент може аутоматски да позива. Алате се региструју при креирању агента:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Мулти-Агентна координација**. Можете креирати више агената са различитим специјализацијама и координисати њихов рад:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Интеграција Azure Identiу**. Оквир користи `AzureCliCredential` (или `DefaultAzureCredential`) за безбедну аутентификацију без кључева, што елиминише потребу за директним управљањем API кључевима.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (раније Azure AI Agent Service) је управљана платформа за изградњу, примењивање и скалирање агената. Подржава агенте са упитима, агенте засноване на гласу и хостоване агенте, са подржаним моделима и алатима из Microsoft Foundry.

Foundry пружа идентитет, скалабилност и посматрање. Ваш избор типа агента одређује да ли Foundry управља оркестрацијом или покреће ваш властити агентски код.

Овај курс користи Microsoft Agent Framework са Foundry Agent Service V2. Распоредите свој код оквира као хостованог агента када желите хостовање под управом Foundry.

Статус прегледа зависи од могућности. Microsoft Copilot harness (preview) је опциони runtime, не статус целе услуге.

SDK исечци и концепти thread/run испод илуструју старију Agent Service API, а не V2 Responses API стек курса. Користите повезану [тренутну документацију о агентима са упитима](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) за тај модел. Стари пример креира агента са кориснички дефинисаним алатом:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Основни концепти

Microsoft Foundry Agent Service има следеће основне концепте:

- **Агент**. Microsoft Foundry Agent Service се интегрише са Microsoft Foundry. Унутар Microsoft Foundry, AI агент делује као "паметна" микросервис апликација која се може користити за одговарање на питања (RAG), обављање радњи или потпуну аутоматизацију радних токова. Ово постиже комбинацијом моћи генеративних AI модела са алатима који му омогућавају приступ и интеракцију са изворима података из стварног света. Ево примера агента:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    У овом примеру, агент је креиран са моделом `gpt-5-mini`, именом `my-agent` и упутствима `You are helpful agent`. Агент је опремљен алатима и ресурсима за извршавање задатака интерпретације кода.

- **Нит и поруке**. Нит је други важан концепт. Представља разговор или интеракцију између агента и корисника. Нити се могу користити за праћење напретка разговора, чување контекстуалних информација и управљање стањем интеракције. Ево примера нити:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    У претходном коду, креирана је нит. Након тога, порука се шаље нити. Позивом `create_and_process_run`, агенту се тражи да обави рад на нити. Коначно, поруке се преузимају и записују да би се видела агенциева реакција. Поруке указују на напредак разговора између корисника и агента. Такође је важно разумети да поруке могу бити различитих типова као што су текст, слика или фајл, што значи да је агентски рад резултирао, на пример, сликом или текстуалним одговором. Као програмер, онда можете користити те информације за даљу обраду одговора или његово представљање кориснику.

- **Интегрише се са Microsoft Agent Framework**. Microsoft Foundry Agent Service беспрекорно ради са Microsoft Agent Framework, што значи да можете градити агенте користећи `FoundryChatClient` и распоређивати их преко Agent Service за производне сценарије.

**Случајеви употребе**: Microsoft Foundry Agent Service је дизајниран за апликације у предузећима које захтевају безбедно, скалабилно и флексибилно распоређивање AI агената.

## Која је разлика између ових приступа?
 
Делује као да постоји преклапање, али постоје кључне разлике у погледу дизајна, могућности и циљних случајева употребе:
 
- **Microsoft Agent Framework (MAF)**: SDK спреман за производњу за изградњу AI агената. Пружа поједностављени API за креирање агената са позивима алата, управљањем разговором и интеграцијом Azure идентитета.
- **Microsoft Foundry Agent Service**: Платформа и услуга за распоређивање у Microsoft Foundry за агенте. Пружа уграђену повезаност са сервисима као што су Azure OpenAI, Azure AI Search, Bing Search и извршавање кода.
 
Још увек нисте сигурни који одабрати?

### Случајеви употребе
 
Хајде да видимо да ли вам можемо помоћи проласком кроз неке уобичајене случајеве употребе:
 
> П: Градим производне апликације AI агената и желим да почнем брзо
>

>О: Microsoft Agent Framework је сјајан избор. Пружа једноставан, питонички API преко `FoundryChatClient` који вам омогућава да дефинишете агенте са алатима и упутствима у само неколико редова кода.

>П: Потребна ми је распоређеност на нивоу предузећа са Azure интеграцијама као што су Search и извршавање кода
>
> О: Microsoft Foundry Agent Service је најбољи избор. То је платформа која пружа уграђене могућности за више модела, Azure AI Search, Bing Search и Azure Functions. Једноставно је градити агенте у Foundry порталу и распоређивати их у скали.
 
> П: Још увек сам збуњен, само ми дајте једну опцију
>
> О: Почните са Microsoft Agent Framework-ом да градите своје агенте, а онда користите Microsoft Foundry Agent Service када вам треба да их распоредите и скалирате у производњи. Овај приступ вам омогућава брзе итерације на логици агента уз јасан пут ка распоређивању у предузећу.
 
Хајде да сажмемо кључне разлике у табели:

| Оквир | Фокус | Основни концепти | Случајеви употребе |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Поједностављени SDK агента са позивом алата | Агенти, Алатке, Azure идентитет | Изградња AI агената, коришћење алата, мулти-степени радни токови |
| Microsoft Foundry Agent Service | Флексибилни модели, корпоративна безбедност, генерисање кода, позив алата | Модуларност, сарадња, оркестрација процеса | Безбедна, скалабилна и флексибилна имплементација AI агената |

## Врсте Microsoft агената на први поглед

Microsoft класификује агенте по платформи, тако да иста реч може описивати различите опције. Почните са једним питањем: **ко контролише оркестрацију и извршавање — Microsoft или ви?** Оркестрација значи одлучивање шта ће се следеће догодити: позвати модел, користити алат, или делегирати рад. РUNTIME је окружење које извршава те кораке.

Одвојите то питање од типова агената заснованих на понашању из Лекције 01. Асистент за путовања заснован на циљевима може користити неколико различитих Microsoft платформи. Овде бираш како да га направиш и покренеш, а не мењаш његов циљ. Прво одлучи колико извршења агента треба да контролишеш, па упореди опције платформи.

### Microsoft 365 Copilot

Ако ваши корисници раде у Microsoft 365 Copilot-у, одаберите између проширења Copilot-овог сопственог покретача и повезивања агента са својим покретачем. Оба приступа могу да сместе агента тамо где људи раде; важна разлика је ко контролише његове моделе и оркестрацију.

| Тип | Шта је | Ко га покреће | Прави се са |
| --- | --- | --- | --- |
| Декларативни агент | Додаје ваше инструкције, знање и акције Copilot-овом оркестратору и моделима. Наслеђује Microsoft 365 безбедност, усаглашеност и захтеве за одговорни AI. | Microsoft покреће покретач у Microsoft 365. Није потребно додатно хостовање агента. | Agent Builder или Copilot Studio; Work IQ Dev Tools су тренутна препорука за подржане про-код сценарије. |
| Агент са прилагођеним покретачем | Омогућава избор модела, оркестрације, знања и вештина за комплексне, аутономне или сценарије агент-против-агента. | Ваш одабрани покретач ради ван уграђене Copilot оркестрације. Прилагођена решења захтевају хостовање ван Microsoft 365; Copilot Studio пружа управљану опцију. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Немојте бирати само по апликацији у којој се агент појављује. Teams или Outlook искуство не значи аутоматски декларативног агента. Ако вам требају сопствени модели и оркестрација иза тог искуства, размислите уместо тога о агенту са прилагођеним покретачем. Са прилагођеним покретачем сте такође одговорни да ваше решење испуњава захтеве за безбедност, усаглашеност и одговорни AI.

### Microsoft Foundry Agent Service

У Azure-у, Foundry Agent Service нуди сличан избор између конфигурације и кода. Одаберите агента са упитом када инструкције, модел и алати описују шта вам треба. Одаберите хостованог агента када ваша апликација треба да обезбеди оквир и оркестрацију.

| Тип | Шта је | Ко га покреће | Одаберите га када |
| --- | --- | --- | --- |
| Агент са упитом | Верзионисана конфигурација модела, инструкција и алата, позивана преко Responses API-ја. | Foundry управља оркестрацијом и окружењем. | Желите најбржи пут без припремања оркестрационог кода. |
| Агент заснован на гласовном упиту | Агент за глас у реалном времену повезан преко Voice Live. | Foundry управља гласовном оркестрацијом. | Потребна вам је говорна интеракција без потребе за хостовањем гласовне оркестрације. |
| Хостовани агент | Ваш код и оквир, као Microsoft Agent Framework или LangGraph, покренути у контејнеру. | Ви контролишете логику агента; Foundry обезбеђује крајњу тачку, идентитет, скалабилност и посматрање. | Потребан вам је сопствени оквир, стање, посредник, или мулти-агентска оркестрација. Ово је пут за имплементацију кода Агент Фрејмворка из курса. |

Позивање Foundry не захтева сачуваног агента. Позовите Responses API директно ако ваша апликација обезбеђује модел, инструкције и алате при сваком захтеву. Ова опција је јасно различита од сачуваног агента са упитом: дефиниција агента живи у вашој апликацији, а не као верзионисан Foundry агент ресурс.

> [!NOTE]
> Foundry декларативни радни токови (преглед) су пензионисани 1. децембра 2026. Користите оркестрацију засновану на коду са Microsoft Agent Framework уместо тога. Ова пензионисање не утиче на оркестрацију засновану на коду у хостованим агентима. Погледајте [упутство за миграцију радног тока](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — окружење за извршавање, не нови тип агента

Harness је мотор око модела који покреће агентску петљу. **Microsoft Copilot harness (преглед)** одлучује следећи корак у току извршавања, позива алате, примењује вештине, ради са фајловима у пескованом окружењу и делегира задатке подагентима. Microsoft управља том петљом и песковником; ви обезбеђујете знање, вештине и алате.

**У Foundry-у (јавни преглед)**, који је најављен 28. октобра 2026, harness је опционално извршно окружење за агенте са упитом. Ваш ресурс остаје агент са упитом и даље га позивате преко Responses API-ја. Избор овог окружења не претвара агента у хостованог агента.

Додаје уграђене алате за датотечни систем, шкољку, веб-преузимање и подагенте, поред подржаних MCP алата и поново употребљивих вештина пакетираних као фасцикле са `SKILL.md`. Сваки разговор добија посебан песковани радни простор. Повежите ову идеју с [умрежавањем контекста из Лекције 12](../12-context-engineering/README.md): вештине дају агенту поново употребљиве процедуре и контекст за његов рад.

**У Copilot Studio (преглед)**, harness је алтернатива стандардном harness-у. Опишите агента природним језиком уместо да креирате јасне теме разговора. Вештине замењују алате за упите, куке замењују теме, а интерпретатор кода је уграђен. Меморија (преглед) додаје контекст из претходних интеракција; погледајте [Лекцију 13](../13-agent-memory/README.md) за основне концепте меморије. Изградња, тестирање, евалуација и коришћење ових агената могу трошити Copilot кредите кроз наплату по коришћењу.

Проверите границе прегледа пре избора. У Foundry-у изаберите harness само при креирању агента; не можете променити постојећег агента, и bring-your-own-model није подржан. У Copilot Studio-у такође бирајући при креирању, али тренутна документација подржава креирање агента са harness-ом из агента са стандардним harness-ом; враћање назад није подржано. Не претпостављајте да две платформе имају идентичне опције миграције. Microsoft не препоручује Foundry harness преглед за продукционе радне оптерећења.

### Који да изаберем?

> П: Мој агент је у Teams или Outlook и желим да Microsoft покреће све.
>
> О: Изаберите декларативни агент користећи Copilot-ов мотор Microsoft 365.

> П: Желим најбржег контролисаног агента у Azure-у.
>
> О: Почните са Foundry агентом са упитом.

> П: Мој агент са упитом треба мулти-степени рад са фајловима, алатима и вештинама, и преглед је у реду.
>
> О: Размотрите агента са упитом са Microsoft Copilot harness-ом (преглед).

> П: Потребан ми је сопствени оквир, стање, посредник или мулти-агентска оркестрација.
>
> О: Изаберите Foundry хостованог агента.

> П: Потребни су ми сопствени модели и оркестрација, али корисници упознају агента у Microsoft 365 Copilot-у.
>
> О: Изаберите агента са прилагођеним покретачем.

Пропоручено правило: **Желите да Microsoft покреће мозак? Декларативни или агент са упитом. Треба да контролишете мозак? Агент са прилагођеним покретачем или хостовани агент.** Овде, "мозак" значи оркестрацију, а не само избор модела.

### Провера знања

**1. Да ли је Microsoft Copilot harness нови тип агента?**

<details>
<summary>Одговор</summary>

Не. То је избор извршног окружења; Foundry агент са упитом остаје агент са упитом.
</details>

**2. Који типовни Foundry агента користи Microsoft Agent Framework код?**

<details>
<summary>Одговор</summary>

Хостовани агент.
</details>

**3. Који тип Microsoft 365 агента користи Copilot-овог сопственог оркестратора?**

<details>
<summary>Одговор</summary>

Декларативни агент.
</details>

## Могу ли директно интегрисати своје постојеће Azure екосистемске алате, или ми требају самостална решења?

Одговор је да, можете интегрисати своје постојеће Azure екосистемске алате директно посебно са Microsoft Foundry Agent Service јер је направљен да беспрекорно ради са осталим Azure услугама. На пример, могли бисте интегрисати Bing, Azure AI Search и Azure Functions. Постоји и дубока интеграција са Microsoft Foundry.

Microsoft Agent Framework такође интегрише Azure услуге преко `FoundryChatClient` и Azure идентитета, што вам омогућава да директно позивате Azure сервисе из својих алата агента.

## Примери кода

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Имате ли још питања о AI Agent Framework-у?

Придружите се [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) да упознате друге ученике, посетите канцеларијска времена и добијете одговоре на питања о AI агентима.

## Референце

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Преглед Microsoft Agent Framework-а</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Поређење декларативних и агената са прилагођеним покретачем у Microsoft 365 Copilot-у</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Преглед Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Агенти са упитом у Microsoft Foundry-у</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Коришћење Microsoft Copilot harness-а са агентима са упитом (преглед)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Најава Microsoft Copilot harness-а у Foundry-у (28. октобар 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness у Copilot Studio-у (преглед)</a>

## Претходна лекција

[Увод у AI агенте и случајеве употребе агената](../01-intro-to-ai-agents/README.md)

## Следећа лекција

[Разумевање агентских образаца дизајна](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->