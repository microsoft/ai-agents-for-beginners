[![Как проектировать хороших ИИ-агентов](../../../translated_images/ru/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Нажмите на изображение выше, чтобы посмотреть видео к этому уроку)_

# Шаблон проектирования с использованием инструментов

Инструменты интересны тем, что позволяют ИИ-агентам обладать более широкими возможностями. Вместо ограниченного набора действий, которые может выполнять агент, добавление инструмента позволяет ему выполнять самые разные действия. В этой главе мы рассмотрим шаблон проектирования с использованием инструментов, который описывает, как ИИ-агенты могут применять определённые инструменты для достижения своих целей.

## Введение

В этом уроке мы постараемся ответить на следующие вопросы:

- Что представляет собой шаблон проектирования с использованием инструментов?
- Для каких задач его можно применять?
- Какие элементы/и строительные блоки нужны для реализации этого шаблона проектирования?
- Какие особые аспекты следует учитывать, чтобы создавать надёжных ИИ-агентов с помощью шаблона проектирования с использованием инструментов?

## Цели обучения

После прохождения этого урока вы сможете:

- Дать определение шаблону проектирования с использованием инструментов и объяснить его назначение.
- Определять задачи, для которых подходит шаблон проектирования с использованием инструментов.
- Понимать ключевые элементы, необходимые для реализации этого шаблона проектирования.
- Учитывать аспекты, важные для обеспечения надёжности ИИ-агентов, использующих этот шаблон проектирования.

## Что представляет собой шаблон проектирования с использованием инструментов?

Шаблон **проектирования с использованием инструментов** предусматривает предоставление LLM возможности взаимодействовать с внешними инструментами для достижения конкретных целей. Инструменты — это код, который агент может выполнять для совершения действий. Инструментом может быть простая функция, например калькулятор, или вызов API сторонней службы, например для получения котировок акций или прогноза погоды. В контексте ИИ-агентов инструменты предназначены для выполнения агентами в ответ на **вызовы функций, сгенерированные моделью**.

## Для каких задач его можно применять?

ИИ-агенты могут использовать инструменты для выполнения сложных задач, получения информации или принятия решений. Шаблон проектирования с использованием инструментов часто применяют в ситуациях, требующих динамического взаимодействия с внешними системами, такими как базы данных, веб-службы или интерпретаторы кода. Эта возможность полезна для множества задач, в том числе:

- **Динамическое получение информации:** Агенты могут обращаться к внешним API или базам данных за актуальными данными (например, запрашивать данные в базе SQLite для анализа, получать котировки акций или сведения о погоде).
- **Выполнение и интерпретация кода:** Агенты могут выполнять код или сценарии для решения математических задач, создания отчётов или проведения симуляций.
- **Автоматизация рабочих процессов:** Автоматизация повторяющихся или многоэтапных рабочих процессов с помощью таких интегрированных инструментов, как планировщики задач, службы электронной почты или конвейеры данных.
- **Поддержка клиентов:** Агенты могут взаимодействовать с CRM-системами, платформами обработки обращений или базами знаний, чтобы отвечать на запросы пользователей.
- **Создание и редактирование контента:** Агенты могут использовать такие инструменты, как средства проверки грамматики, суммаризаторы текста или средства оценки безопасности контента, для помощи в создании материалов.

## Какие элементы/и строительные блоки нужны для реализации шаблона проектирования с использованием инструментов?

Эти строительные блоки позволяют ИИ-агенту выполнять широкий спектр задач. Рассмотрим ключевые элементы, необходимые для реализации шаблона проектирования с использованием инструментов:

- **Схемы/функций и инструментов**: Подробные определения доступных инструментов, включая имя функции, её назначение, обязательные параметры и ожидаемые результаты. Эти схемы позволяют LLM понимать, какие инструменты доступны и как формировать корректные запросы.

- **Логика выполнения функций**: Определяет, как и когда вызываются инструменты с учётом намерений пользователя и контекста беседы. Она может включать модули планирования, механизмы маршрутизации или условные сценарии, динамически определяющие использование инструментов.

- **Система обработки сообщений**: Компоненты, управляющие ходом диалога между сообщениями пользователя, ответами LLM, вызовами инструментов и их результатами.

- **Инфраструктура интеграции инструментов**: Инфраструктура, связывающая агента с различными инструментами — от простых функций до сложных внешних служб.

- **Обработка ошибок и проверка данных**: Механизмы обработки сбоев при выполнении инструментов, проверки параметров и управления непредвиденными ответами.

- **Управление состоянием**: Отслеживает контекст беседы, предыдущие взаимодействия с инструментами и постоянные данные, обеспечивая согласованность диалога в несколько ходов.

Далее подробнее рассмотрим/вызов функций и инструментов.
 
### Вызов/функций и инструментов

Вызов функций — основной способ, позволяющий большим языковым моделям ((LLM)) взаимодействовать с инструментами. Термины «функция» и «инструмент» часто употребляются как взаимозаменяемые, поскольку «функции» (— это блоки повторно используемого кода,) то есть «инструменты», с помощью которых агенты выполняют задачи. Чтобы запустить код функции, LLM должна сопоставить запрос пользователя с описанием функции. Для этого LLM передают схему с описаниями всех доступных функций. Затем LLM выбирает наиболее подходящую для задачи функцию и возвращает её имя и аргументы. Выбранная функция вызывается, её ответ передаётся обратно LLM, которая использует эту информацию, чтобы ответить на запрос пользователя.

Чтобы реализовать вызов функций для агентов, разработчикам потребуются:

1. Модель LLM с поддержкой вызова функций
2. Схема с описаниями функций
3. Код для каждой описанной функции

Для наглядности рассмотрим пример получения текущего времени в городе:

1. **Инициализируйте LLM с поддержкой вызова функций:**

    Не все модели поддерживают вызов функций, поэтому важно убедиться, что используемая вами LLM поддерживает эту возможность.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> поддерживает вызов функций. Для начала создадим клиент OpenAI для работы с Azure OpenAI **Responses API** (через стабильную `/openai/v1/` конечную точку — без `api_version` дополнительных настроек). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Создайте схему функции**:

    Затем определим схему JSON, содержащую имя функции, описание её назначения, а также имена и описания параметров функции.
    Затем передадим эту схему ранее созданному клиенту вместе с запросом пользователя узнать время в Сан-Франциско. Важно отметить, что возвращается **вызов инструмента,** а **не** окончательный ответ на вопрос. Как упоминалось ранее, LLM возвращает имя выбранной для задачи функции и аргументы, которые будут ей переданы.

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

    Теперь, когда LLM выбрала функцию, которую нужно запустить, необходимо реализовать и выполнить код для этой задачи.
    Можно написать код для получения текущего времени на Python. Также понадобится код для извлечения имени и аргументов из response_message чтобы получить окончательный результат.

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

Вызов функций — основа большинства, если не всех, вариантов использования инструментов в агентах. Однако иногда бывает непросто реализовать его с нуля.
Как мы узнали в [уроке 2,](../../../02-explore-agentic-frameworks) агентные платформы предоставляют готовые строительные блоки для реализации работы с инструментами.
 
## Примеры использования инструментов с агентными платформами

Вот несколько примеров реализации шаблона проектирования с использованием инструментов на разных агентных платформах:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> — это платформа с открытым исходным кодом для создания ИИ-агентов. Она упрощает использование вызова функций: инструменты можно определять как функции Python с помощью `@tool` декоратора. Платформа управляет обменом данными между моделью и вашим кодом. Кроме того, она предоставляет доступ к готовым инструментам, например File Search и Code Interpreter, через `FoundryChatClient`.

На следующей схеме показан процесс вызова функций с помощью Microsoft Agent Framework:

![вызов функций](../../../translated_images/ru/functioncalling-diagram.a84006fc287f6014.webp)

В Microsoft Agent Framework инструменты определяются как функции с декораторами. Можно преобразовать `get_current_time` функцию, которую мы рассмотрели ранее, в инструмент с помощью `@tool` декоратора. Платформа автоматически сериализует функцию и её параметры, формируя схему для отправки в LLM.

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

Инструменты не обязательно должны быть функциями в вашем собственном коде. Сервер, поддерживающий протокол Model Context Protocol ((MCP, который рассматривается в [уроке 11),](../11-agentic-protocols/README.md)) публикует свои инструменты вместе со схемами, а платформа может загрузить их так же, как сериализует функцию с декоратором. `MCPStreamableHTTPTool` подключается к такому серверу по HTTP, считывает схемы инструментов и предоставляет их модели вместе с локальными инструментами.

В примере ниже используется сервер веб-поиска, размещённый на <a href="https://keenable.ai" target="_blank">Keenable</a>. Его можно использовать бесплатно, без учётной записи и ключа API (число запросов ограничено для каждого IP-адреса), поэтому для работы нужны только учётные данные модели. Как и при использовании любого удалённого инструмента, запросы, сформированные моделью, отправляются на этот сервер.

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

Сервер публикует два инструмента: `search_web_pages` и `fetch_page_content`. Когда для ответа на вопрос нужна актуальная информация, модель вызывает `search_web_pages`, получает названия, URL-адреса и фрагменты текста и формирует на их основе ответ. Это тот же цикл, что и в `get_current_time` примере выше.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) — это управляемая служба, а не ещё одна агентная платформа. Важно, где выполняется инструмент: Foundry запускает размещённые инструменты, например Code Interpreter, а ваша программа должна выполнить вызов пользовательской функции и вернуть результат. В диалоге можно хранить историю обмена сообщениями между ходами; классический API/run для потоков не требуется.

Представьте, что аналитик по продажам в Contoso использует локальную функцию для получения авторизованных данных о продажах. Затем размещённый инструмент может проанализировать эти данные, не выполняя код, сгенерированный моделью, на рабочей станции аналитика.

![Работа Agentic Service на практике](../../../translated_images/ru/agent-service-in-action.34fb465c9a84659e.webp)

В следующем примере отдельно показан этап анализа с использованием синтетических данных. Он напрямую вызывает Responses API проекта, не создавая постоянного агента. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) требует поддержки со стороны модели и региона и может повлечь отдельную плату за контейнер. Он **не** требуется для учебного блокнота.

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

## Какие особые аспекты следует учитывать, чтобы создавать надёжных ИИ-агентов с помощью шаблона проектирования с использованием инструментов?

Часто возникает опасение, что динамически формируемый LLM SQL может создавать угрозы безопасности, в частности риск SQL-инъекций или вредоносных действий, например удаления базы данных или внесения в неё нежелательных изменений. Эти опасения обоснованны, но их можно эффективно устранить, правильно настроив разрешения на доступ к базе данных. Для большинства баз данных это означает настройку доступа только для чтения. Для таких служб баз данных, как PostgreSQL или Azure SQL, приложению следует назначить роль (SELECT) с правами чтения.

Дополнительную защиту обеспечивает запуск приложения в безопасной среде. В корпоративных сценариях данные обычно извлекаются из рабочих систем, преобразуются и помещаются в базу данных или хранилище данных с доступом только для чтения и удобной схемой. Такой подход обеспечивает безопасность данных, оптимизирует их производительность и доступность, а также ограничивает приложение доступом только для чтения.

## Примеры кода

Завершите [настройку блокнота Foundry](../00-course-setup/README.md#verify-your-setup). В блокноте Python используются локальные функции-инструменты; удалённый сервер инструментов или ключ API модели не нужны.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Остались вопросы о шаблонах проектирования с использованием инструментов?

Присоединяйтесь к [Discord-серверу Microsoft Foundry,](https://discord.com/invite/ATgtXmAS5D) чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.

## Дополнительные ресурсы

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Практический семинар по Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Практический семинар по мультиагентной системе Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Обзор Microsoft Agent Framework</a>

## Быстрая проверка этого агента (Необязательно)

После того как вы научитесь развёртывать агентов в [уроке 16,](../16-deploying-scalable-agents/README.md)вы сможете выполнить быструю проверку агента из этого урока: `TravelToolAgent` (вызывает ли он по-прежнему свои инструменты и отвечает ли на запросы?) с помощью [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)См. [`tests/README.md`](../tests/README.md) инструкции по его запуску.

## Предыдущий урок

[Основы шаблонов проектирования агентных систем](../03-agentic-design-patterns/README.md)

## Следующий урок

[RAG для агентных систем](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->