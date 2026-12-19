[![Как да проектираме добри AI агенти](../../../translated_images/bg/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Щракнете върху изображението по-горе, за да гледате видеоклип на този урок)_

# Шаблон за проектиране „Използване на инструменти“

Инструментите са интересни, защото позволяват на AI агентите да разполагат с по-широк набор от възможности. Вместо агентът да има ограничен набор от действия, които може да изпълнява, добавянето на инструмент му позволява да изпълнява широк спектър от действия. В тази глава ще разгледаме шаблона за проектиране „Използване на инструменти“, който описва как AI агентите могат да използват конкретни инструменти за постигане на целите си.

## Въведение

В този урок ще потърсим отговори на следните въпроси:

- Какво представлява шаблонът за проектиране „Използване на инструменти“?
- За какви случаи на употреба може да се приложи?
- Кои са елементите/градивните блокове, необходими за прилагането на шаблона за проектиране?
- Какви специални съображения трябва да се вземат предвид при използването на шаблона „Използване на инструменти“ за изграждане на надеждни AI агенти?

## Цели на обучението

След като завършите този урок, ще можете да:

- Дефинирате шаблона за проектиране „Използване на инструменти“ и неговата цел.
- Определяте случаите на употреба, за които е приложим шаблонът за проектиране „Използване на инструменти“.
- Разбирате ключовите елементи, необходими за прилагането на шаблона за проектиране.
- Разпознавате съображенията за гарантиране на надеждността на AI агентите, използващи този шаблон за проектиране.

## Какво представлява шаблонът за проектиране „Използване на инструменти“?

Фокусът на **шаблона за проектиране „Използване на инструменти“** е да се даде на LLM възможност да взаимодейства с външни инструменти за постигане на конкретни цели. Инструментите са код, който агентът може да изпълни, за да извършва действия. Инструментът може да бъде проста функция, например калкулатор, или извикване на API на услуга на трета страна, например за проверка на цените на акции или прогноза за времето. В контекста на AI агентите инструментите са предназначени да се изпълняват от агентите в отговор на **извиквания на функции, генерирани от модела**.

## За какви случаи на употреба може да се приложи?

AI агентите могат да използват инструменти за изпълнение на сложни задачи, извличане на информация или вземане на решения. Шаблонът за проектиране „Използване на инструменти“ често се използва в ситуации, изискващи динамично взаимодействие с външни системи, като бази данни, уеб услуги или интерпретатори на код. Тази възможност е полезна за различни случаи на употреба, включително:

- **Динамично извличане на информация:** Агентите могат да изпращат заявки към външни API или бази данни, за да извличат актуални данни (например изпращане на заявка към база данни SQLite за анализ на данни, извличане на цени на акции или информация за времето).
- **Изпълнение и интерпретиране на код:** Агентите могат да изпълняват код или скриптове за решаване на математически задачи, генериране на отчети или провеждане на симулации.
- **Автоматизиране на работни процеси:** Автоматизиране на повтарящи се или многоетапни работни процеси чрез интегриране на инструменти като планировчици на задачи, имейл услуги или конвейери за данни.
- **Обслужване на клиенти:** Агентите могат да взаимодействат със системи за управление на взаимоотношенията с клиенти (CRM), платформи за обработка на заявки или бази от знания, за да разрешават запитвания на потребители.
- **Създаване и редактиране на съдържание:** Агентите могат да използват инструменти като граматични коректори, обобщители на текст или оценители на безопасността на съдържание, за да подпомагат създаването на съдържание.

## Кои са елементите/градивните блокове, необходими за прилагането на шаблона за проектиране „Използване на инструменти“?

Тези градивни блокове позволяват на AI агента да изпълнява широк спектър от задачи. Нека разгледаме ключовите елементи, необходими за прилагането на шаблона за проектиране „Използване на инструменти“:

- **Схеми на/функции и инструменти**: Подробни описания на наличните инструменти, включително име на функцията, предназначение, задължителни параметри и очаквани резултати. Тези схеми позволяват на LLM да разбере кои инструменти са налични и как да съставя валидни заявки.

- **Логика за изпълнение на функции**: Определя как и кога се извикват инструментите въз основа на намерението на потребителя и контекста на разговора. Това може да включва модули за планиране, механизми за маршрутизиране или условни потоци, които динамично определят използването на инструментите.

- **Система за обработка на съобщения**: Компоненти, които управляват потока на разговора между входящите данни от потребителя, отговорите на LLM, извикванията на инструменти и резултатите от тях.

- **Рамка за интегриране на инструменти**: Инфраструктура, която свързва агента с различни инструменти, независимо дали става дума за прости функции или сложни външни услуги.

- **Обработка на грешки и проверка**: Механизми за обработка на неуспешно изпълнение на инструменти, проверка на параметри и управление на неочаквани отговори.

- **Управление на състоянието**: Проследява контекста на разговора, предишните взаимодействия с инструменти и постоянните данни, за да гарантира последователност при разговори с множество ходове.

След това нека разгледаме/по-подробно извикването на функции и инструменти.
 
### Извикване на/функции и инструменти

Извикването на функции е основният начин, по който даваме възможност на големите езикови модели (LLM) да взаимодействат с инструменти. Често ще виждате „функция“ и „инструмент“ да се използват взаимозаменяемо, защото „функциите“ (са блокове с многократно използваем код) — това са „инструментите“, които агентите използват за изпълнение на задачи. За да се извика кодът на дадена функция, LLM трябва да сравни заявката на потребителя с описанието на функцията. За тази цел към LLM се изпраща схема, съдържаща описанията на всички налични функции. След това LLM избира най-подходящата функция за задачата и връща името ѝ и аргументите. Избраната функция се извиква, отговорът ѝ се изпраща обратно към LLM, който използва информацията, за да отговори на заявката на потребителя.

За да реализирате извикване на функции за агенти, ще ви трябват:

1. LLM модел, който поддържа извикване на функции
2. Схема, съдържаща описания на функциите
3. Кодът за всяка описана функция

Нека илюстрираме това с примера за получаване на текущия час в даден град:

1. **Инициализирайте LLM, който поддържа извикване на функции:**

    Не всички модели поддържат извикване на функции, затова е важно да проверите дали LLM, който използвате, поддържа тази възможност.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> поддържа извикване на функции. Можем да започнем, като инициализираме клиента на OpenAI към Azure OpenAI **Responses API** (стабилната `/openai/v1/` крайна точка — не е необходим `api_version` е необходим). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Създайте схема на функция**:

    След това ще дефинираме JSON схема, съдържаща името на функцията, описание на това, което тя прави, както и имената и описанията на параметрите ѝ.
    След това ще предадем тази схема на създадения по-рано клиент заедно със заявката на потребителя за намиране на часа в Сан Франциско. Важно е да се отбележи, че **извикване на инструмент** е резултатът, който се връща, **а не** окончателният отговор на въпроса. Както споменахме по-рано, LLM връща името на функцията, избрана за задачата, и аргументите, които ще ѝ бъдат предадени.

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

    След като LLM избере коя функция да се изпълни, трябва да се напише и изпълни кодът, който изпълнява задачата.
    Можем да напишем на Python код за получаване на текущия час. Ще трябва също да напишем код за извличане на името и аргументите от response_message за получаване на крайния резултат.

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

Извикването на функции е в основата на повечето, ако не и на всички, проекти за използване на инструменти от агенти, но понякога може да е предизвикателство да го реализирате от нулата.
Както научихме в [урок 2](../../../02-explore-agentic-frameworks) агентните рамки предоставят готови градивни блокове за прилагане на използването на инструменти.
 
## Примери за използване на инструменти с агентни рамки

Ето няколко примера за прилагане на шаблона за проектиране „Използване на инструменти“ с различни агентни рамки:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> е рамка с отворен код за създаване на AI агенти. Тя опростява използването на извикване на функции, като ви позволява да дефинирате инструменти като функции на Python с `@tool` декоратора. Рамката управлява двупосочната комуникация между модела и вашия код. Тя предоставя и достъп до готови инструменти като File Search и Code Interpreter чрез `FoundryChatClient`.

Следващата диаграма илюстрира процеса на извикване на функции с Microsoft Agent Framework:

![извикване на функции](../../../translated_images/bg/functioncalling-diagram.a84006fc287f6014.webp)

В Microsoft Agent Framework инструментите се дефинират като функции с декоратори. Можем да преобразуваме `get_current_time` функцията, която видяхме по-рано, в инструмент, като използваме `@tool` декоратора. Рамката автоматично ще сериализира функцията и параметрите ѝ, като създаде схемата, която да изпрати на LLM.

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

Инструментите не е задължително да бъдат функции във вашия код. Сървър, който поддържа Model Context Protocol (MCP, разгледан в [урок 11](../11-agentic-protocols/README.md)) предоставя инструментите си заедно със схемите им, а рамката може да ги зареди по същия начин, по който сериализира функция с декоратор. `MCPStreamableHTTPTool` се свързва с такъв сървър по HTTP, прочита схемите на инструментите и ги предлага на модела заедно с всички локални инструменти.

В примера по-долу се използва сървърът за търсене в уеб, хостван от <a href="https://keenable.ai" target="_blank">Keenable</a>. Той е безплатен за използване и не изисква акаунт или API ключ (заявките са ограничени по честота за всеки IP адрес), така че единствените идентификационни данни, от които се нуждаете, са тези за вашия модел. Както при всеки отдалечен инструмент, заявките, които моделът формулира, се изпращат към този сървър.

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

Сървърът предоставя два инструмента: `search_web_pages` и `fetch_page_content`. Когато даден въпрос изисква актуална информация, моделът извиква `search_web_pages`, получава заглавия, URL адреси и текстови откъси и формулира отговора си въз основа на тях — същият цикъл като в `get_current_time` примера по-горе.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) е управлявана услуга, а не втора агентна рамка. Има значение къде се изпълнява даден инструмент: Foundry изпълнява хоствани инструменти като Code Interpreter, докато вашето приложение трябва да изпълни извикването на персонализирана функция и да върне резултата ѝ. Разговорът може да съхранява историята между отделните ходове; класическият API за/изпълнение на нишка не е необходим.

Представете си търговски анализатор в Contoso. Локална функция може да извлече оторизирани данни за продажбите. След това хостван инструмент може да анализира тези данни, без да изпълнява генериран от модела код на работната станция на анализатора.

![Услугата за агенти в действие](../../../translated_images/bg/agent-service-in-action.34fb465c9a84659e.webp)

Следващият пример разглежда отделно стъпката за анализ, като използва синтетични данни. Той извиква директно Responses API на проекта, без да създава постоянен агент. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) изисква поддържан модел и регион и може да доведе до допълнителна такса за контейнера. Той **не** е необходим за бележника на урока.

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

## Какви специални съображения трябва да се вземат предвид при използването на шаблона „Използване на инструменти“ за изграждане на надеждни AI агенти?

Често срещано опасение във връзка с SQL, генериран динамично от LLM, е сигурността, по-специално рискът от SQL инжектиране или злонамерени действия като изтриване или манипулиране на базата данни. Макар тези опасения да са основателни, те могат ефективно да се намалят чрез правилно конфигуриране на разрешенията за достъп до базата данни. За повечето бази данни това включва конфигуриране на базата данни само за четене. При услуги за бази данни като PostgreSQL или Azure SQL на приложението трябва да бъде зададена роля (SELECT) само за четене.

Изпълнението на приложението в защитена среда осигурява допълнителна защита. В корпоративни сценарии данните обикновено се извличат от оперативни системи и се преобразуват в база данни или хранилище на данни само за четене с удобна за потребителя схема. Така данните се защитават и оптимизират за производителност и достъпност, а приложението получава ограничен достъп само за четене.

## Примерен код

Завършете [настройката на бележника във Foundry](../00-course-setup/README.md#verify-your-setup). Бележникът на Python използва локални функции като инструменти; не са необходими отдалечен сървър за инструменти или API ключ за модел.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Имате още въпроси относно шаблоните за проектиране „Използване на инструменти“?

Присъединете се към [Discord сървъра на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) и се запознайте с други обучаеми, участвайте в часове за консултации и получете отговори на въпросите си за AI агентите.

## Допълнителни ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Уъркшоп за Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Уъркшоп за мултиагентен творчески автор Contoso</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Общ преглед на Microsoft Agent Framework</a>

## Бърз тест на този агент (По избор)

След като научите как да внедрявате агенти в [урок 16](../16-deploying-scalable-agents/README.md), можете да направите бърз тест на агента от този урок: `TravelToolAgent` (продължава ли да извиква инструментите си и да отговаря?) с [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)Вижте [`tests/README.md`](../tests/README.md) как да го стартирате.

## Предишен урок

[Разбиране на агентните шаблони за проектиране](../03-agentic-design-patterns/README.md)

## Следващ урок

[Агентен RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->