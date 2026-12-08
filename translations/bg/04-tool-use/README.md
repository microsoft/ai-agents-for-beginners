[![Как да проектираме добри AI агенти](../../../translated_images/bg/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Щракнете върху изображението по-горе, за да гледате видеоклип към този урок)_

# Шаблон за използване на инструменти

Инструментите са интересни, защото позволяват на AI агентите да разполагат с по-широк набор от възможности. Вместо агентът да има ограничен набор от действия, които може да извършва, добавянето на инструмент му позволява да изпълнява много по-широк набор от действия. В тази глава ще разгледаме шаблона за използване на инструменти, който описва как AI агентите могат да използват конкретни инструменти, за да постигат целите си.

## Въведение

В този урок ще потърсим отговор на следните въпроси:

- Какво представлява шаблонът за използване на инструменти?
- За какви случаи на употреба може да се приложи?
- Кои са елементите/градивните блокове, необходими за реализиране на шаблона за проектиране?
- Какви особености трябва да се имат предвид при използването на шаблона за използване на инструменти за създаване на надеждни AI агенти?

## Цели на обучението

След като завършите този урок, ще можете да:

- Дефинирате шаблона за използване на инструменти и неговата цел.
- Определяте случаите на употреба, за които е приложим шаблонът за използване на инструменти.
- Разбирате ключовите елементи, необходими за реализиране на шаблона за проектиране.
- Разпознавате особеностите, които трябва да се вземат предвид, за да се гарантира надеждността на AI агентите, използващи този шаблон за проектиране.

## Какво представлява шаблонът за използване на инструменти?

Шаблонът за **използване на инструменти** е насочен към предоставянето на LLM възможност да взаимодейства с външни инструменти, за да постига конкретни цели. Инструментите са код, който агентът може да изпълнява, за да извършва действия. Инструментът може да бъде проста функция, например калкулатор, или извикване на API на услуга на трета страна, например за проверка на цените на акциите или прогнозата за времето. В контекста на AI агентите инструментите са предназначени да се изпълняват от агентите в отговор на **извиквания на функции, генерирани от модела**.

## За какви случаи на употреба може да се приложи?

AI агентите могат да използват инструменти за изпълнение на сложни задачи, извличане на информация или вземане на решения. Шаблонът за използване на инструменти често се прилага в сценарии, изискващи динамично взаимодействие с външни системи, като бази данни, уеб услуги или интерпретатори на код. Тази възможност е полезна за различни случаи на употреба, включително:

- **Динамично извличане на информация:** Агентите могат да отправят заявки към външни API или бази данни, за да извличат актуални данни (например отправяне на заявка към база данни SQLite за анализ на данни, извличане на цени на акции или информация за времето).
- **Изпълнение и интерпретиране на код:** Агентите могат да изпълняват код или скриптове, за да решават математически задачи, да генерират отчети или да извършват симулации.
- **Автоматизация на работни потоци:** Автоматизиране на повтарящи се или многоетапни работни потоци чрез интегриране на инструменти като планировчици на задачи, имейл услуги или канали за данни.
- **Обслужване на клиенти:** Агентите могат да взаимодействат със CRM системи, платформи за заявки за поддръжка или бази от знания, за да отговарят на въпросите на потребителите.
- **Създаване и редактиране на съдържание:** Агентите могат да използват инструменти като проверка на граматиката, обобщаване на текст или оценка на безопасността на съдържанието, за да подпомагат създаването на съдържание.

## Кои са елементите/градивните блокове, необходими за реализиране на шаблона за използване на инструменти?

Тези градивни блокове позволяват на AI агента да изпълнява широк набор от задачи. Нека разгледаме ключовите елементи, необходими за реализиране на шаблона за използване на инструменти:

- **Функции/схеми на инструменти**: Подробни дефиниции на наличните инструменти, включително име на функцията, предназначение, задължителни параметри и очаквани резултати. Тези схеми помагат на LLM да разбере кои инструменти са налични и как да състави валидни заявки.

- **Логика за изпълнение на функции**: Определя как и кога се извикват инструментите въз основа на намерението на потребителя и контекста на разговора. Това може да включва модули за планиране, механизми за маршрутизиране или условни потоци, които динамично определят използването на инструментите.

- **Система за обработка на съобщения**: Компоненти, които управляват потока на разговора между входните данни от потребителя, отговорите на LLM, извикванията на инструменти и резултатите от тях.

- **Рамка за интегриране на инструменти**: Инфраструктура, която свързва агента с различни инструменти, независимо дали са прости функции или сложни външни услуги.

- **Обработка на грешки и проверка**: Механизми за справяне с неуспешно изпълнение на инструменти, проверка на параметрите и управление на неочаквани отговори.

- **Управление на състоянието**: Проследява контекста на разговора, предишните взаимодействия с инструменти и постоянните данни, за да осигури последователност в разговорите с множество ходове.

След това нека разгледаме подробно/извикването на функции и инструменти.
 
### Извикване на/функции и инструменти

Извикването на функции е основният начин, по който позволяваме на големите езикови модели (LLM) да взаимодействат с инструменти. Често ще виждате думите „функция“ и „инструмент“ да се използват взаимозаменяемо, защото „функциите“ (блокове с повторно използваем код) са „инструментите“, които агентите използват за изпълнение на задачи. За да бъде извикан кодът на дадена функция, LLM трябва да сравни заявката на потребителя с описанието на функциите. За тази цел на LLM се изпраща схема, съдържаща описанията на всички налични функции. След това LLM избира най-подходящата функция за задачата и връща името ѝ и аргументите. Избраната функция се извиква, отговорът ѝ се изпраща обратно към LLM, който използва информацията, за да отговори на заявката на потребителя.

За да реализирате извикване на функции за агенти, ще ви са необходими:

1. Модел LLM, който поддържа извикване на функции
2. Схема, съдържаща описанията на функциите
3. Кодът за всяка описана функция

За илюстрация ще използваме примера за получаване на текущото време в даден град:

1. **Инициализирайте LLM, който поддържа извикване на функции:**

    Не всички модели поддържат извикване на функции, затова е важно да проверите дали LLM, който използвате, поддържа тази възможност.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> поддържа извикване на функции. Започваме с инициализиране на клиента OpenAI за Azure OpenAI **Responses API** (стабилната `/openai/v1/` крайна точка — без `api_version` необходимост от). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Създайте схема на функция**:

    След това ще дефинираме JSON схема, съдържаща името на функцията, описание на нейното действие, както и имената и описанията на параметрите ѝ.
    След това ще предадем тази схема на създадения по-рано клиент заедно със заявката на потребителя за намиране на часа в Сан Франциско. Важно е да се отбележи, че се връща **извикване на инструмент** а не **крайният** отговор на въпроса. Както беше споменато по-рано, LLM връща името на избраната за задачата функция и аргументите, които ще ѝ бъдат предадени.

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
  
1. **Кодът на функцията, необходим за изпълнение на задачата:**

    След като LLM избере функцията, която трябва да бъде изпълнена, трябва да се реализира и изпълни кодът, който изпълнява задачата.
    Можем да реализираме код на Python за получаване на текущото време. Ще трябва също да напишем код за извличане на името и аргументите от response_message за получаване на крайния резултат.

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

Извикването на функции е в основата на повечето, ако не и на всички реализации на използване на инструменти от агенти, но понякога реализацията му от нулата може да бъде трудна.
Както научихме в [урок 2](../../../02-explore-agentic-frameworks) агентните рамки предоставят готови градивни блокове за реализиране на използване на инструменти.
 
## Примери за използване на инструменти с агентни рамки

Ето няколко примера за реализиране на шаблона за използване на инструменти с различни агентни рамки:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> е AI рамка с отворен код за създаване на AI агенти. Тя опростява процеса на използване на извиквания на функции, като ви позволява да дефинирате инструменти като функции на Python с `@tool` декоратора. Рамката управлява двупосочната комуникация между модела и вашия код. Тя предоставя и достъп до готови инструменти като File Search и Code Interpreter чрез `FoundryChatClient`.

Следната диаграма илюстрира процеса на извикване на функции с Microsoft Agent Framework:

![извикване на функции](../../../translated_images/bg/functioncalling-diagram.a84006fc287f6014.webp)

В Microsoft Agent Framework инструментите се дефинират като функции с декоратор. Можем да преобразуваме `get_current_time` функцията, която разгледахме по-рано, в инструмент, като използваме `@tool` декоратора. Рамката автоматично сериализира функцията и нейните параметри, като създава схемата за изпращане към LLM.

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

#### Инструменти от MCP сървър

Инструментите не е задължително да бъдат функции във вашия собствен код. Сървър, който поддържа Model Context Protocol (MCP, разгледан в [урок 11](../11-agentic-protocols/README.md)) публикува своите инструменти заедно със схемите им, а рамката може да ги зареди по същия начин, по който сериализира функция с декоратор. `MCPStreamableHTTPTool` се свързва с такъв сървър през HTTP, прочита схемите на инструментите и ги предоставя на модела заедно с локалните инструменти.

В примера по-долу се използва сървърът за търсене в уеб, който се хоства от <a href="https://keenable.ai" target="_blank">Keenable</a>. Той е безплатен за използване и не изисква акаунт или API ключ (заявките имат ограничение за честота по IP адрес), така че единствените ви удостоверителни данни са тези за модела. Както при всеки отдалечен инструмент, заявките, които моделът формулира, се изпращат към този сървър.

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

Сървърът предоставя два инструмента: `search_web_pages` и `fetch_page_content`. Когато за даден въпрос е необходима актуална информация, моделът извиква `search_web_pages`, получава заглавия, URL адреси и текстови откъси, след което формулира отговора си въз основа на тях — същият цикъл, както в `get_current_time` примера по-горе.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) е управлявана услуга, а не втора агентна рамка. Важно е къде се изпълнява инструментът: Foundry изпълнява хоствани инструменти, като Code Interpreter, докато приложението ви трябва да изпълни извикването на персонализирана функция и да върне резултата ѝ. Един разговор може да съхранява историята между ходовете; класическият интерфейс за/API на run не е необходим.

Представете си анализатор по продажбите в Contoso. Локална функция може да извлече оторизирани данни за продажбите. След това хостван инструмент може да анализира тези данни, без да изпълнява генериран от модела код на работната станция на анализатора.

![Услугата за агенти в действие](../../../translated_images/bg/agent-service-in-action.34fb465c9a84659e.webp)

Следващият пример изолира стъпката на анализа, като използва синтетични данни. Той извиква директно Responses API на проекта, без да създава постоянен агент. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) изисква поддържан модел и регион и може да доведе до отделни такси за контейнера. Той **не е** необходим за тетрадката на урока.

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

## Какви особености трябва да се имат предвид при използването на шаблона за използване на инструменти за създаване на надеждни AI агенти?

Често срещано притеснение при SQL, генериран динамично от LLM, е сигурността, и по-специално рискът от SQL инжектиране или злонамерени действия, като изтриване или манипулиране на базата данни. Макар тези притеснения да са основателни, те могат ефективно да се ограничат чрез правилно конфигуриране на разрешенията за достъп до базата данни. За повечето бази данни това включва конфигуриране на базата данни като достъпна само за четене. При услуги за бази данни като PostgreSQL или Azure SQL на приложението трябва да се присвои роля (SELECT) .

Изпълнението на приложението в защитена среда повишава допълнително защитата. В корпоративни сценарии данните обикновено се извличат и трансформират от оперативните системи в база данни или хранилище на данни с достъп само за четене и удобна за потребителя схема. Този подход гарантира, че данните са защитени и оптимизирани за производителност и достъпност, а приложението има ограничен достъп само за четене.

## Примерни кодове

Завършете настройката на [тетрадката на Foundry](../00-course-setup/README.md#verify-your-setup). Тетрадката на Python използва локални функции за инструменти и не изисква отдалечен сървър за инструменти или API ключ за модел.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Имате още въпроси относно шаблоните за проектиране за използване на инструменти?

Присъединете се към [Discord сървъра на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) за да се срещнете с други обучаеми, да участвате в консултационни часове и да получите отговори на въпросите си за AI агентите.

## Допълнителни ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Уъркшоп за Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Уъркшоп за Contoso Creative Writer с множество агенти</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Общ преглед на Microsoft Agent Framework</a>

## Бърза проверка на този агент (По избор)

След като научите как да разполагате агенти в [урок 16](../16-deploying-scalable-agents/README.md), можете да извършите бърза проверка на `TravelToolAgent` (дали все още извиква инструментите си и отговаря) с помощта на [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Вижте [`tests/README.md`](../tests/README.md) как да го изпълните.

## Предишен урок

[Разбиране на агентните шаблони за проектиране](../03-agentic-design-patterns/README.md)

## Следващ урок

[Агентен RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->