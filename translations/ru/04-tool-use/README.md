[![Как проектировать эффективных ИИ-агентов](../../../translated_images/ru/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Нажмите на изображение выше, чтобы посмотреть видео к этому уроку)_

# Шаблон проектирования с использованием инструментов

Инструменты интересны тем, что позволяют ИИ-агентам обладать более широкими возможностями. Вместо ограниченного набора действий агент может выполнять самые разные действия, если добавить инструмент. В этой главе мы рассмотрим шаблон проектирования с использованием инструментов, который описывает, как ИИ-агенты могут применять конкретные инструменты для достижения своих целей.

## Введение

В этом уроке мы постараемся ответить на следующие вопросы:

- Что такое шаблон проектирования с использованием инструментов?
- Для каких сценариев его можно применять?
- Каковы его элементы/и строительные блоки, необходимые для реализации шаблона проектирования?
- Какие особые аспекты следует учитывать при использовании шаблона проектирования с инструментами для создания заслуживающих доверия ИИ-агентов?

## Цели обучения

По завершении этого урока вы сможете:

- Определять шаблон проектирования с использованием инструментов и его назначение.
- Определять сценарии, в которых применим шаблон проектирования с использованием инструментов.
- Понимать ключевые элементы, необходимые для реализации шаблона проектирования.
- Учитывать факторы, обеспечивающие заслуживающую доверия работу ИИ-агентов с этим шаблоном проектирования.

## Что такое шаблон проектирования с использованием инструментов?

Шаблон проектирования **с использованием инструментов** предоставляет LLM возможность взаимодействовать с внешними инструментами для достижения конкретных целей. Инструменты — это код, который агент может выполнять для совершения действий. Инструментом может быть простая функция, например калькулятор, или вызов API сторонней службы, например для получения курса акций или прогноза погоды. В контексте ИИ-агентов инструменты предназначены для выполнения агентами в ответ на **вызовы функций, сгенерированные моделью**.

## Для каких сценариев его можно применять?

ИИ-агенты могут использовать инструменты для выполнения сложных задач, получения информации или принятия решений. Шаблон проектирования с использованием инструментов часто применяется в сценариях, требующих динамического взаимодействия с внешними системами, например базами данных, веб-службами или интерпретаторами кода. Эта возможность полезна в самых разных сценариях, в том числе:

- **Динамическое получение информации:** Агенты могут обращаться к внешним API или базам данных за актуальными данными (например, запрашивать данные в базе SQLite для анализа, получать курсы акций или сведения о погоде).
- **Выполнение и интерпретация кода:** Агенты могут выполнять код или скрипты для решения математических задач, создания отчетов или проведения симуляций.
- **Автоматизация рабочих процессов:** Автоматизация повторяющихся или многоэтапных рабочих процессов за счет интеграции таких инструментов, как планировщики задач, почтовые службы или конвейеры данных.
- **Поддержка клиентов:** Агенты могут взаимодействовать с CRM-системами, платформами обработки обращений или базами знаний, чтобы отвечать на запросы пользователей.
- **Создание и редактирование контента:** Агенты могут использовать такие инструменты, как средства проверки грамматики, суммаризаторы текста или средства оценки безопасности контента, чтобы помогать создавать материалы.

## Каковы элементы/и строительные блоки, необходимые для реализации шаблона проектирования с использованием инструментов?

Эти строительные блоки позволяют ИИ-агенту выполнять самые разные задачи. Рассмотрим ключевые элементы, необходимые для реализации шаблона проектирования с использованием инструментов:

- **Функции/и схемы инструментов**: Подробные описания доступных инструментов, включая имя функции, ее назначение, обязательные параметры и ожидаемые результаты. Благодаря этим схемам LLM понимает, какие инструменты доступны и как формировать корректные запросы.

- **Логика выполнения функций**: Определяет, как и когда вызываются инструменты с учетом намерения пользователя и контекста диалога. Это могут быть модули планирования, механизмы маршрутизации или условные потоки, которые динамически определяют использование инструментов.

- **Система обработки сообщений**: Компоненты, управляющие ходом диалога между сообщениями пользователя, ответами LLM, вызовами инструментов и результатами их работы.

- **Платформа интеграции инструментов**: Инфраструктура, которая подключает агента к различным инструментам — от простых функций до сложных внешних служб.

- **Обработка ошибок и проверка**: Механизмы для обработки сбоев при выполнении инструментов, проверки параметров и управления неожиданными ответами.

- **Управление состоянием**: Отслеживает контекст диалога, предыдущие взаимодействия с инструментами и сохраненные данные, чтобы обеспечивать согласованность между несколькими ходами диалога.

Далее подробнее рассмотрим/вызов функций и инструментов.
 
### Вызов/функций и инструментов

Вызов функций — основной способ, с помощью которого мы предоставляем большим языковым моделям (LLM) возможность взаимодействовать с инструментами. Термины «функция» и «инструмент» часто используют как синонимы, поскольку «функции» — это (блоки многократно используемого кода,) которые агенты используют для выполнения задач. Чтобы вызвать код функции, LLM должна сопоставить запрос пользователя с описанием функции. Для этого LLM передают схему с описаниями всех доступных функций. Затем LLM выбирает наиболее подходящую для задачи функцию и возвращает ее имя и аргументы. Выбранная функция вызывается, а ее ответ передается обратно LLM, которая использует эту информацию, чтобы ответить на запрос пользователя.

Чтобы реализовать вызов функций для агентов, разработчикам понадобятся:

1. модель LLM с поддержкой вызова функций
2. схема с описаниями функций
3. код для каждой описанной функции

Для примера рассмотрим получение текущего времени в городе:

1. **Инициализация LLM с поддержкой вызова функций:**

    Не все модели поддерживают вызов функций, поэтому важно проверить, поддерживает ли его используемая вами LLM.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> поддерживает вызов функций. Для начала создадим клиент OpenAI, подключенный к Azure OpenAI **Responses API** (к стабильной `/openai/v1/` конечной точке — без `api_version` необходимости). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Создание схемы функции**:

    Далее определим схему JSON, содержащую имя функции, описание ее назначения, а также имена и описания параметров функции.
    Затем передадим эту схему созданному ранее клиенту вместе с запросом пользователя узнать время в Сан-Франциско. Важно отметить, что возвращается **вызов инструмента,** а **не** окончательный ответ на вопрос. Как уже упоминалось, LLM возвращает имя выбранной для задачи функции и аргументы, которые будут ей переданы.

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
  
1. **Код функции, необходимый для выполнения задачи:**

    После того как LLM выбрала функцию для запуска, нужно реализовать и выполнить код, который решает задачу.
    Можно написать на Python код для получения текущего времени. Кроме того, нужно написать код для извлечения имени и аргументов из response_message для получения окончательного результата.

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

Вызов функций лежит в основе большинства, если не всех, схем проектирования агентов с использованием инструментов. Однако иногда реализовать его с нуля бывает непросто.
Как мы узнали в [уроке 2](../../../02-explore-agentic-frameworks) агентные платформы предоставляют готовые строительные блоки для реализации использования инструментов.
 
## Примеры использования инструментов с агентными платформами

Вот несколько примеров реализации шаблона проектирования с использованием инструментов на разных агентных платформах:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> — это платформа ИИ с открытым исходным кодом для создания ИИ-агентов. Она упрощает вызов функций: инструменты можно определять как функции Python с помощью `@tool` декоратора. Платформа обрабатывает обмен данными между моделью и вашим кодом. Она также предоставляет доступ к готовым инструментам, таким как File Search и Code Interpreter, с помощью `FoundryChatClient`.

На следующей диаграмме показан процесс вызова функций с помощью Microsoft Agent Framework:

![вызов функций](../../../translated_images/ru/functioncalling-diagram.a84006fc287f6014.webp)

В Microsoft Agent Framework инструменты определяются как функции с декораторами. Ранее рассмотренную `get_current_time` функцию можно превратить в инструмент с помощью `@tool` декоратора. Платформа автоматически сериализует функцию и ее параметры, создавая схему для передачи LLM.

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

#### Инструменты с MCP-сервера

Инструменты не обязательно должны быть функциями в вашем коде. Сервер, поддерживающий протокол Model Context Protocol (MCP, который рассматривается в [уроке 11](../11-agentic-protocols/README.md)) публикует свои инструменты вместе со схемами, и платформа может загрузить их так же, как сериализует функцию с декоратором. `MCPStreamableHTTPTool` подключается к такому серверу по HTTP, считывает схемы инструментов и предоставляет их модели наряду с локальными инструментами.

В приведенном ниже примере используется сервер веб-поиска, размещенный на <a href="https://keenable.ai" target="_blank">Keenable</a>. Им можно пользоваться бесплатно, без учетной записи или ключа API (количество запросов ограничено для каждого IP-адреса), поэтому для работы нужны только учетные данные вашей модели. Как и при использовании любого удаленного инструмента, запросы, сформированные моделью, отправляются на этот сервер.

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

Сервер публикует два инструмента: `search_web_pages` и `fetch_page_content`. Когда для ответа на вопрос нужна актуальная информация, модель вызывает `search_web_pages`, получает заголовки, URL-адреса и фрагменты текста, а затем формирует из них ответ — так же, как в `get_current_time` примере выше.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) — это управляемая служба, а не отдельная агентная платформа. Важно, где выполняется инструмент: Foundry выполняет размещенные инструменты, например Code Interpreter, а пользовательское приложение должно выполнять вызов пользовательской функции и возвращать результат. Диалог может хранить историю между ходами; классический API/run для thread не требуется.

Представьте аналитика отдела продаж в компании Contoso. Локальная функция может получать разрешенные к использованию данные о продажах. Затем размещенный инструмент может анализировать эти данные, не запуская код, сгенерированный моделью, на рабочей станции аналитика.

![Агентная служба в действии](../../../translated_images/ru/agent-service-in-action.34fb465c9a84659e.webp)

В следующем примере отдельно рассматривается этап анализа на синтетических данных. Он напрямую вызывает Responses API проекта, не создавая постоянного агента. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) требует поддерживаемой модели и региона и может повлечь отдельную плату за контейнер. Он **не** обязателен для записной книжки урока.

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

## Какие особые аспекты следует учитывать при использовании шаблона проектирования с инструментами для создания заслуживающих доверия ИИ-агентов?

Распространенная проблема при использовании SQL, динамически сгенерированного LLM, — безопасность, в частности риск SQL-инъекции или вредоносных действий, например удаления базы данных или внесения в нее изменений. Эти опасения обоснованны, но их можно эффективно устранить, правильно настроив разрешения доступа к базе данных. Для большинства баз данных это означает, что нужно настроить доступ только для чтения. Для таких служб баз данных, как PostgreSQL или Azure SQL, приложению следует назначить роль (SELECT) — доступ только для чтения.

Дополнительную защиту обеспечивает запуск приложения в безопасной среде. В корпоративных сценариях данные обычно извлекаются из рабочих систем, преобразуются и загружаются в базу данных или хранилище данных с доступом только для чтения и удобной схемой. Такой подход обеспечивает безопасность данных, оптимизирует производительность и доступность, а также ограничивает доступ приложения правами только для чтения.

## Примеры кода

Завершите [настройку записной книжки Foundry](../00-course-setup/README.md#verify-your-setup). В записной книжке Python используются локальные функции-инструменты; удаленный сервер инструментов и ключ API модели не требуются.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Остались вопросы о шаблонах проектирования с использованием инструментов?

Присоединяйтесь к [Discord-серверу Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , чтобы пообщаться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.

## Дополнительные ресурсы

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Практический семинар по Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Практический семинар Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Обзор Microsoft Agent Framework</a>

## Проверка работоспособности этого агента (Необязательно)

После того как вы научитесь развертывать агентов в [уроке 16](../16-deploying-scalable-agents/README.md), вы сможете проверить работоспособность агента из этого урока: `TravelToolAgent` (по-прежнему ли он вызывает свои инструменты и отвечает?) с помощью [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). См. [`tests/README.md`](../tests/README.md) , чтобы узнать, как его запустить.

## Предыдущий урок

[Основы агентных шаблонов проектирования](../03-agentic-design-patterns/README.md)

## Следующий урок

[Агентный RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->