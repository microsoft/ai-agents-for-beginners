[![Як проєктувати хороших ШІ-агентів](../../../translated_images/uk/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Натисніть зображення вище, щоб переглянути відео цього уроку)_

# Шаблон проєктування використання інструментів

Інструменти цікаві тим, що дають змогу ШІ-агентам мати ширший спектр можливостей. Замість обмеженого набору дій, які агент може виконувати, додавання інструмента дає йому змогу виконувати широкий спектр дій. У цьому розділі ми розглянемо шаблон проєктування використання інструментів, який описує, як ШІ-агенти можуть використовувати певні інструменти для досягнення своїх цілей.

## Вступ

У цьому уроці ми спробуємо відповісти на такі запитання:

- Що таке шаблон проєктування використання інструментів?
- Для яких випадків його можна застосувати?
- Які елементи/будівельні блоки потрібні для реалізації цього шаблону проєктування?
- Які особливі моменти слід враховувати під час використання шаблону проєктування використання інструментів для створення надійних ШІ-агентів?

## Цілі навчання

Після завершення цього уроку ви зможете:

- Визначати шаблон проєктування використання інструментів та його призначення.
- Визначати випадки, у яких можна застосувати шаблон проєктування використання інструментів.
- Розуміти ключові елементи, необхідні для реалізації цього шаблону проєктування.
- Враховувати вимоги до надійності ШІ-агентів, що використовують цей шаблон проєктування.

## Що таке шаблон проєктування використання інструментів?

**Шаблон проєктування використання інструментів** зосереджений на наданні великим мовним моделям (LLM) можливості взаємодіяти із зовнішніми інструментами для досягнення певних цілей. Інструменти — це код, який агент може виконати для здійснення певних дій. Інструментом може бути проста функція, наприклад калькулятор, або виклик API сторонньої служби, наприклад для пошуку ціни акцій чи прогнозу погоди. У контексті ШІ-агентів інструменти призначені для виконання агентами у відповідь на **виклики функцій, згенеровані моделлю**.

## Для яких випадків його можна застосувати?

ШІ-агенти можуть використовувати інструменти для виконання складних завдань, отримання інформації або ухвалення рішень. Шаблон проєктування використання інструментів часто застосовують у сценаріях, що вимагають динамічної взаємодії із зовнішніми системами, як-от базами даних, вебслужбами або інтерпретаторами коду. Ця можливість корисна для низки різних випадків, зокрема:

- **Динамічне отримання інформації:** агенти можуть надсилати запити до зовнішніх API або баз даних, щоб отримувати актуальні дані (наприклад, запитувати дані для аналізу з бази SQLite, отримувати ціни акцій або інформацію про погоду).
- **Виконання та інтерпретація коду:** агенти можуть виконувати код або сценарії для розв’язання математичних задач, створення звітів або проведення симуляцій.
- **Автоматизація робочих процесів:** автоматизація повторюваних або багатоетапних робочих процесів за допомогою інтеграції таких інструментів, як планувальники завдань, служби електронної пошти або конвеєри даних.
- **Підтримка клієнтів:** агенти можуть взаємодіяти із системами CRM, платформами для обробки запитів або базами знань, щоб відповідати на запитання користувачів.
- **Створення та редагування вмісту:** агенти можуть використовувати такі інструменти, як засоби перевірки граматики, узагальнювачі тексту або засоби оцінювання безпеки вмісту, щоб допомагати зі створенням вмісту.

## Які елементи/будівельні блоки потрібні для реалізації шаблону проєктування використання інструментів?

Ці будівельні блоки дають ШІ-агенту змогу виконувати широкий спектр завдань. Розгляньмо ключові елементи, необхідні для реалізації шаблону проєктування використання інструментів:

- **Схеми функцій/інструментів**: докладні визначення доступних інструментів, зокрема назва функції, призначення, обов’язкові параметри та очікувані результати. Ці схеми дають LLM змогу зрозуміти, які інструменти доступні та як формувати коректні запити.

- **Логіка виконання функцій**: визначає, як і коли викликаються інструменти залежно від намірів користувача та контексту розмови. Вона може включати модулі планування, механізми маршрутизації або умовні потоки, які динамічно визначають використання інструментів.

- **Система обробки повідомлень**: компоненти, які керують перебігом розмови між введенням користувача, відповідями LLM, викликами інструментів і результатами роботи інструментів.

- **Платформа інтеграції інструментів**: інфраструктура, що під’єднує агента до різних інструментів, простих функцій чи складних зовнішніх служб.

- **Обробка помилок і перевірка**: механізми обробки помилок під час виконання інструментів, перевірки параметрів і керування неочікуваними відповідями.

- **Керування станом**: відстежує контекст розмови, попередні взаємодії з інструментами та збережені дані, щоб забезпечити узгодженість під час взаємодій у кілька ходів.

Далі докладніше розгляньмо виклик функцій/інструментів.
 
### Виклик функцій/інструментів

Виклик функцій — це основний спосіб, у який ми даємо великим мовним моделям (LLM) змогу взаємодіяти з інструментами. Часто поняття «функція» та «інструмент» використовують як взаємозамінні, оскільки «функції» (блоки повторно використовуваного коду) — це «інструменти», за допомогою яких агенти виконують завдання. Щоб викликати код функції, LLM має порівняти запит користувача з описом функції. Для цього LLM надсилається схема з описами всіх доступних функцій. Потім LLM вибирає найбільш відповідну функцію для завдання та повертає її назву й аргументи. Вибрану функцію викликають, її відповідь надсилають назад до LLM, яка використовує цю інформацію, щоб відповісти на запит користувача.

Щоб реалізувати виклик функцій для агентів, розробникам знадобляться:

1. Модель LLM, яка підтримує виклик функцій
2. Схема з описами функцій
3. Код для кожної описаної функції

Розгляньмо приклад отримання поточного часу в місті:

1. **Ініціалізуйте LLM, яка підтримує виклик функцій:**

    Не всі моделі підтримують виклик функцій, тому важливо перевірити, чи підтримує його LLM, яку ви використовуєте.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> підтримує виклик функцій. Спершу можна ініціалізувати клієнт OpenAI для Azure OpenAI **Responses API** (стабільна кінцева точка `/openai/v1/` — `api_version` не потрібен). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Створіть схему функції**:

    Далі визначимо схему JSON, що містить назву функції, опис її призначення, а також назви й описи параметрів функції.
    Потім передамо цю схему створеному раніше клієнту разом із запитом користувача про час у Сан-Франциско. Важливо пам’ятати, що повертається **виклик інструмента**, а **не** остаточна відповідь на запитання. Як згадувалося раніше, LLM повертає назву вибраної для завдання функції та аргументи, які буде їй передано.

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
  
1. **Код функції, необхідний для виконання завдання:**

    Тепер, коли LLM вибрала функцію для запуску, потрібно реалізувати й виконати код, який виконає завдання.
    Ми можемо реалізувати код для отримання поточного часу мовою Python. Також потрібно написати код для вилучення назви й аргументів із response_message, щоб отримати кінцевий результат.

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

Виклик функцій є основою більшості, якщо не всіх, проєктів використання інструментів агентами, однак реалізувати його з нуля іноді буває складно.
Як ми дізналися в [Уроці 2](../../../02-explore-agentic-frameworks), агентні платформи надають готові будівельні блоки для реалізації використання інструментів.
 
## Приклади використання інструментів з агентними платформами

Ось кілька прикладів реалізації шаблону проєктування використання інструментів за допомогою різних агентних платформ:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> — це платформа з відкритим вихідним кодом для створення ШІ-агентів. Вона спрощує використання викликів функцій, даючи змогу визначати інструменти як функції Python за допомогою декоратора `@tool`. Платформа керує двосторонньою взаємодією між моделлю та вашим кодом. Вона також надає доступ до готових інструментів, як-от File Search і Code Interpreter, через `FoundryChatClient`.

На такій діаграмі показано процес виклику функцій за допомогою Microsoft Agent Framework:

![виклик функцій](../../../translated_images/uk/functioncalling-diagram.a84006fc287f6014.webp)

У Microsoft Agent Framework інструменти визначаються як функції з декораторами. Ми можемо перетворити функцію `get_current_time`, яку бачили раніше, на інструмент за допомогою декоратора `@tool`. Платформа автоматично серіалізує функцію та її параметри, створюючи схему для надсилання до LLM.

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

#### Інструменти із сервера MCP

Інструментами не обов’язково мають бути функції у вашому коді. Сервер, який підтримує Model Context Protocol (MCP, розглядається в [Уроці 11](../11-agentic-protocols/README.md)), публікує свої інструменти разом із їхніми схемами, і платформа може завантажити їх так само, як вона серіалізує функцію з декоратором. `MCPStreamableHTTPTool` під’єднується до такого сервера через HTTP, зчитує схеми інструментів і пропонує їх моделі разом із будь-якими локальними інструментами.

У прикладі нижче використовується сервер вебпошуку, розміщений на <a href="https://keenable.ai" target="_blank">Keenable</a>. Він безкоштовний і не вимагає облікового запису чи ключа API (кількість запитів обмежена для кожної IP-адреси), тож потрібні лише облікові дані для вашої моделі. Як і у випадку з будь-яким віддаленим інструментом, запити, сформовані моделлю, надсилаються на цей сервер.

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

Сервер публікує два інструменти: `search_web_pages` і `fetch_page_content`. Коли для відповіді на запитання потрібна актуальна інформація, модель викликає `search_web_pages`, отримує назви, URL-адреси й текстові фрагменти та формує з них відповідь — так само, як у наведеному вище прикладі з `get_current_time`.
  
### Служба агентів Microsoft Foundry

[Служба агентів Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) — це керована служба, а не друга агентна платформа. Важливо, де саме працює інструмент: Foundry виконує розміщені інструменти, як-от Code Interpreter, тоді як ваша програма має виконати виклик власної функції та повернути результат. Розмова може зберігати історію між ходами; класичний API thread/run не потрібен.

Уявімо аналітика з продажів у Contoso. Локальна функція може отримувати дозволені до використання дані про продажі. Потім розміщений інструмент може проаналізувати ці дані, не запускаючи код, згенерований моделлю, на робочій станції аналітика.

![Служба агентів у дії](../../../translated_images/uk/agent-service-in-action.34fb465c9a84659e.webp)

У наведеному нижче прикладі етап аналізу показано окремо за допомогою синтетичних даних. Він безпосередньо викликає Responses API проєкту, не створюючи постійного агента. Для використання [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) потрібні підтримувана модель і регіон, а також може стягуватися окрема плата за контейнер. Для блокнота цього уроку він **не** потрібен.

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

## Які особливі моменти слід враховувати під час використання шаблону проєктування використання інструментів для створення надійних ШІ-агентів?

Поширене занепокоєння щодо SQL-запитів, які LLM генерує динамічно, пов’язане з безпекою, зокрема з ризиком SQL-ін’єкцій або зловмисних дій, як-от видалення чи підроблення даних у базі даних. Ці побоювання обґрунтовані, але їх можна ефективно зменшити, належним чином налаштувавши дозволи на доступ до бази даних. Для більшості баз даних це означає налаштування доступу лише для читання. Для таких служб баз даних, як PostgreSQL або Azure SQL, застосунку слід призначити роль лише для читання (SELECT).

Запуск застосунку в захищеному середовищі ще більше підвищує рівень захисту. У корпоративних сценаріях дані зазвичай вилучають з операційних систем і перетворюють у базі даних або сховищі даних із доступом лише для читання та зручною для користувача схемою. Такий підхід забезпечує безпеку даних, їх оптимізацію для швидкодії та доступності, а також обмежений доступ застосунку лише для читання.

## Приклади коду

Виконайте [налаштування блокнота Foundry](../00-course-setup/README.md#verify-your-setup). У блокноті Python використовуються локальні функції-інструменти; віддалений сервер інструментів або ключ API моделі не потрібен.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Маєте ще запитання про шаблони проєктування використання інструментів?

Приєднуйтеся до [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), щоб познайомитися з іншими учнями, відвідувати години консультацій і отримувати відповіді на запитання про ШІ-агентів.

## Додаткові ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Практикум зі служби агентів Azure AI</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Практикум із мультиагентної системи творчого письма Contoso</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Огляд Microsoft Agent Framework</a>

## Перевірка працездатності цього агента (необов’язково)

Після того як ви навчитеся розгортати агентів в [Уроці 16](../16-deploying-scalable-agents/README.md), можна перевірити працездатність `TravelToolAgent` із цього уроку (чи й досі він викликає свої інструменти та відповідає?) за допомогою [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Дізнайтеся, як це зробити, у розділі [`tests/README.md`](../tests/README.md).

## Попередній урок

[Розуміння агентних шаблонів проєктування](../03-agentic-design-patterns/README.md)

## Наступний урок

[Агентний RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->