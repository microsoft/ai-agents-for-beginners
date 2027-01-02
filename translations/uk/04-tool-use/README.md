[![Як проєктувати ефективних ШІ-агентів](../../../translated_images/uk/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Натисніть зображення вище, щоб переглянути відео цього уроку)_

# Шаблон проєктування використання інструментів

Інструменти цікаві тим, що дають ШІ-агентам змогу мати ширший спектр можливостей. Замість обмеженого набору дій, які може виконувати агент, додавання інструмента дає йому змогу виконувати широкий спектр дій. У цьому розділі ми розглянемо шаблон проєктування використання інструментів, який описує, як ШІ-агенти можуть використовувати певні інструменти для досягнення своїх цілей.

## Вступ

У цьому уроці ми спробуємо відповісти на такі запитання:

- Що таке шаблон проєктування використання інструментів?
- Для яких сценаріїв його можна застосовувати?
- Які елементи/будівельні блоки потрібні для реалізації цього шаблону проєктування?
- Що слід враховувати, використовуючи шаблон проєктування використання інструментів для створення надійних ШІ-агентів?

## Цілі навчання

Після завершення цього уроку ви зможете:

- Давати визначення шаблону проєктування використання інструментів і пояснювати його призначення.
- Визначати сценарії, у яких можна застосовувати шаблон проєктування використання інструментів.
- Розуміти ключові елементи, потрібні для реалізації цього шаблону проєктування.
- Визначати аспекти, які слід враховувати для забезпечення надійності ШІ-агентів, що використовують цей шаблон проєктування.

## Що таке шаблон проєктування використання інструментів?

Шаблон **проєктування використання інструментів** полягає в наданні великим мовним моделям (LLM) можливості взаємодіяти із зовнішніми інструментами для досягнення конкретних цілей. Інструменти — це код, який агент може виконати для виконання певних дій. Інструментом може бути проста функція, наприклад калькулятор, або виклик API сторонньої служби, наприклад для отримання котирувань акцій чи прогнозу погоди. У контексті ШІ-агентів інструменти призначено для виконання агентами у відповідь на **виклики функцій, згенеровані моделлю**.

## Для яких сценаріїв його можна застосовувати?

ШІ-агенти можуть використовувати інструменти для виконання складних завдань, отримання інформації або ухвалення рішень. Шаблон проєктування використання інструментів часто застосовують у сценаріях, що потребують динамічної взаємодії із зовнішніми системами, як-от базами даних, вебслужбами чи інтерпретаторами коду. Ця можливість корисна для багатьох різних сценаріїв, зокрема:

- **Динамічне отримання інформації:** Агенти можуть надсилати запити до зовнішніх API або баз даних, щоб отримувати актуальні дані (наприклад, запитувати дані в базі SQLite для аналізу, отримувати котирування акцій або інформацію про погоду).
- **Виконання та інтерпретація коду:** Агенти можуть виконувати код або сценарії для розв’язання математичних задач, створення звітів чи проведення симуляцій.
- **Автоматизація робочих процесів:** Автоматизація повторюваних або багатокрокових робочих процесів завдяки інтеграції таких інструментів, як планувальники завдань, служби електронної пошти чи конвеєри даних.
- **Підтримка клієнтів:** Агенти можуть взаємодіяти із системами CRM, платформами обробки запитів або базами знань, щоб відповідати на запити користувачів.
- **Створення та редагування вмісту:** Агенти можуть використовувати такі інструменти, як засоби перевірки граматики, узагальнення тексту чи оцінювання безпечності вмісту, щоб допомагати зі створенням матеріалів.

## Які елементи/будівельні блоки потрібні для реалізації шаблону проєктування використання інструментів?

Ці будівельні блоки дають ШІ-агенту змогу виконувати широкий спектр завдань. Розгляньмо ключові елементи, потрібні для реалізації шаблону проєктування використання інструментів:

- **Схеми/функцій та інструментів**: Докладні визначення доступних інструментів, зокрема назва функції, призначення, обов’язкові параметри та очікувані результати. Завдяки цим схемам LLM розуміє, які інструменти доступні та як формувати коректні запити.

- **Логіка виконання функцій**: Визначає, як і коли викликаються інструменти відповідно до намірів користувача та контексту розмови. Це можуть бути модулі планування, механізми маршрутизації або умовні сценарії, які динамічно визначають використання інструментів.

- **Система обробки повідомлень**: Компоненти, що керують перебігом розмови між повідомленнями користувача, відповідями LLM, викликами інструментів і результатами їх роботи.

- **Інфраструктура інтеграції інструментів**: Інфраструктура, яка з’єднує агента з різними інструментами — від простих функцій до складних зовнішніх служб.

- **Обробка помилок і перевірка**: Механізми обробки збоїв під час виконання інструментів, перевірки параметрів і керування неочікуваними відповідями.

- **Керування станом**: Відстежує контекст розмови, попередні взаємодії з інструментами та постійні дані, щоб забезпечувати узгодженість у багатокрокових взаємодіях.

Далі докладніше розгляньмо виклик/функцій та інструментів.
 
### Виклик/функцій та інструментів

Виклик функцій — це основний спосіб, у який ми надаємо великим мовним моделям (LLM) можливість взаємодіяти з інструментами. Терміни «функція» та «інструмент» часто використовують як взаємозамінні, оскільки «функції» (багаторазово використовувані блоки коду) є «інструментами», які агенти використовують для виконання завдань. Щоб виконати код функції, LLM має зіставити запит користувача з описом функції. Для цього LLM надсилають схему з описами всіх доступних функцій. Потім LLM вибирає найвідповіднішу для завдання функцію та повертає її назву й аргументи. Вибрану функцію викликають, її відповідь надсилають LLM, яка використовує цю інформацію, щоб відповісти на запит користувача.

Щоб реалізувати виклик функцій для агентів, розробникам знадобиться:

1. Модель LLM із підтримкою виклику функцій
2. Схема з описами функцій
3. Код кожної описаної функції

Розгляньмо приклад отримання поточного часу в місті:

1. **Ініціалізуйте LLM із підтримкою виклику функцій:**

    Не всі моделі підтримують виклик функцій, тому важливо перевірити, чи підтримує його використовувана вами LLM.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> підтримує виклик функцій. Спочатку можна ініціалізувати клієнт OpenAI для Azure OpenAI **Responses API** (стабільного `/openai/v1/` кінцевого URL — без `api_version` потрібного). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Створіть схему функції**:

    Далі визначимо схему JSON, яка містить назву функції, опис її призначення, а також назви й описи параметрів функції.
    Потім передамо цю схему створеному раніше клієнту разом із запитом користувача про час у Сан-Франциско. Важливо розуміти, що повертається **виклик інструмента,** а **не** остаточна відповідь на запитання. Як згадувалося раніше, LLM повертає назву вибраної для завдання функції та аргументи, які буде їй передано.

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
  
1. **Код функції, потрібний для виконання завдання:**

    Тепер, коли LLM вибрала функцію для запуску, потрібно реалізувати й виконати код, який виконує завдання.
    Код для отримання поточного часу можна реалізувати мовою Python. Також потрібно написати код, щоб отримати назву й аргументи з response_message для отримання остаточного результату.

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

Виклик функцій є основою більшості, якщо не всіх, схем проєктування використання інструментів агентами, однак іноді реалізувати його з нуля буває складно.
Як ми дізналися в [уроці 2](../../../02-explore-agentic-frameworks) агентні фреймворки надають готові будівельні блоки для реалізації використання інструментів.
 
## Приклади використання інструментів з агентними фреймворками

Ось кілька прикладів реалізації шаблону проєктування використання інструментів за допомогою різних агентних фреймворків:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> — це фреймворк із відкритим вихідним кодом для створення ШІ-агентів. Він спрощує виклик функцій, даючи змогу визначати інструменти як функції Python із декоратором `@tool` . Фреймворк забезпечує двосторонній обмін даними між моделлю та вашим кодом. Він також надає доступ до готових інструментів, як-от File Search і Code Interpreter, через `FoundryChatClient`.

На наведеній нижче схемі показано процес виклику функцій за допомогою Microsoft Agent Framework:

![виклик функцій](../../../translated_images/uk/functioncalling-diagram.a84006fc287f6014.webp)

У Microsoft Agent Framework інструменти визначаються як функції з декораторами. Можна перетворити `get_current_time` функцію, яку ми розглядали раніше, на інструмент за допомогою декоратора `@tool` . Фреймворк автоматично серіалізує функцію та її параметри, створюючи схему для надсилання LLM.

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

Інструментами не обов’язково мають бути функції у вашому коді. Сервер, що використовує протокол Model Context Protocol (MCP, про який ішлося в [уроці 11](../11-agentic-protocols/README.md)) , публікує свої інструменти разом зі схемами, і фреймворк може завантажити їх так само, як серіалізує функцію з декоратором. `MCPStreamableHTTPTool` підключається до такого сервера через HTTP, зчитує схеми інструментів і надає їх моделі разом із локальними інструментами.

У прикладі нижче використовується сервер вебпошуку, розміщений на <a href="https://keenable.ai" target="_blank">Keenable</a>. Він безкоштовний і не потребує облікового запису чи ключа API (кількість запитів обмежена для кожної IP-адреси), тож потрібні лише облікові дані для вашої моделі. Як і у випадку з будь-яким віддаленим інструментом, запити, сформовані моделлю, надсилаються на цей сервер.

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

Сервер надає два інструменти: `search_web_pages` і `fetch_page_content`. Коли для відповіді на запитання потрібна актуальна інформація, модель викликає `search_web_pages`, отримує назви, URL-адреси й текстові фрагменти та формує на їх основі відповідь — у такий самий спосіб, як у `get_current_time` прикладі вище.
  
### Служба агентів Microsoft Foundry

[Служба агентів Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) — це керована служба, а не окремий агентний фреймворк. Важливо, де виконується інструмент: Foundry запускає розміщені інструменти, як-от Code Interpreter, тоді як ваша програма має виконати виклик спеціальної функції та повернути її результат. Розмова може зберігати історію між ходами; класичний API/для запуску потоку не потрібен.

Уявімо аналітика з продажів у Contoso. Локальна функція може отримувати дозволені до перегляду дані про продажі. Потім розміщений інструмент може проаналізувати ці дані, не запускаючи код, згенерований моделлю, на робочій станції аналітика.

![Агентна служба в дії](../../../translated_images/uk/agent-service-in-action.34fb465c9a84659e.webp)

У прикладі нижче крок аналізу ізольовано й виконано на синтетичних даних. Він безпосередньо викликає Responses API проєкту, не створюючи постійного агента. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) потребує підтримуваної моделі й регіону та може спричинити окрему плату за контейнер. Він **не** потрібен для навчального блокнота.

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

## Що слід враховувати, використовуючи шаблон проєктування використання інструментів для створення надійних ШІ-агентів?

Поширене занепокоєння щодо SQL-запитів, динамічно згенерованих LLM, стосується безпеки, зокрема ризику SQL-ін’єкції або зловмисних дій, як-от видалення чи підроблення даних у базі. Хоча ці побоювання обґрунтовані, їх можна ефективно зменшити, належно налаштувавши дозволи на доступ до бази даних. Для більшості баз це означає налаштування бази даних у режимі лише для читання. Для служб баз даних, як-от PostgreSQL або Azure SQL, застосунку слід призначити роль лише для читання (SELECT) .

Запуск застосунку в захищеному середовищі забезпечує додатковий захист. У корпоративних сценаріях дані зазвичай вилучають з операційних систем, перетворюють і завантажують у базу даних або сховище даних лише для читання зі зручною для користувача схемою. Такий підхід забезпечує безпеку даних, оптимізує продуктивність і доступність та обмежує застосунок доступом лише для читання.

## Приклади коду

Виконайте [налаштування блокнота Foundry](../00-course-setup/README.md#verify-your-setup). У блокноті Python використовуються локальні функції-інструменти; віддалений сервер інструментів або ключ API моделі не потрібен.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Ще маєте запитання про шаблони проєктування використання інструментів?

Приєднуйтеся до [Discord-спільноти Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , щоб спілкуватися з іншими учнями, відвідувати години консультацій і отримувати відповіді на запитання про ШІ-агентів.

## Додаткові ресурси

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Практичний семінар зі служби Azure AI Agents</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Практичний семінар із мультиагентного сценарію Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Огляд Microsoft Agent Framework</a>

## Швидка перевірка цього агента (Необов’язково)

Після того як ви навчитеся розгортати агентів у [уроці 16](../16-deploying-scalable-agents/README.md), ви зможете виконати швидку перевірку цього уроку: `TravelToolAgent` (чи продовжує він викликати свої інструменти й відповідати?) за допомогою [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Див. [`tests/README.md`](../tests/README.md) , як це запустити.

## Попередній урок

[Розуміння агентних шаблонів проєктування](../03-agentic-design-patterns/README.md)

## Наступний урок

[Агентний RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->