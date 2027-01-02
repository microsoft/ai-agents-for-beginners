# Створення багатоагентних застосунків за допомогою Microsoft Agent Framework Workflow

Цей навчальний посібник допоможе вам розібратися, як створювати багатоагентні застосунки за допомогою Microsoft Agent Framework. Ми розглянемо основні концепції багатоагентних систем, детально вивчимо архітектуру компонента Workflow і розберемо практичні приклади різних шаблонів робочих процесів на Python і .NET.

### Необхідні умови Microsoft Foundry для умовного робочого процесу

Для умовного робочого процесу з уроку 8 потрібен проєкт Foundry із розгортанням, що підтримує Responses API, структурований вивід і вбудовані інструменти прикладу. Також потрібен платний ресурс **Grounding with Bing Search** підключений до проєкту. Увійшовши в систему, ви маєте отримати роль **Foundry User** у проєкті та дозвіл на використання підключення Bing. Щоб створити або змінити підключення, зверніться до адміністратора проєкту з роллю **Foundry Project Manager** . Дотримуйтеся вказівок у розділі [Налаштування курсу](../../../00-course-setup/README.md) щоб увійти в Azure і налаштувати підключення.

## 1\. Розуміння багатоагентних систем

ШІ-агент — це система, можливості якої перевищують можливості звичайної великої мовної моделі (LLM). Він може сприймати середовище, ухвалювати рішення та виконувати дії для досягнення конкретних цілей. Багатоагентна система об’єднує кілька таких агентів, які співпрацюють над розв’язанням задачі, що була б складною або неможливою для одного агента.

### Типові сценарії застосування

  * **Розв’язання складних задач**: Розбиття великого завдання (наприклад, планування корпоративного заходу) на менші підзавдання, які виконують спеціалізовані агенти (наприклад, агент із бюджету, агент із логістики, агент із маркетингу).
  * **Віртуальні помічники**: Основний агент-помічник делегує іншим спеціалізованим агентам такі завдання, як планування розкладу, дослідження та бронювання.
  * **Автоматизоване створення контенту**: Робочий процес, у якому один агент створює чернетку контенту, інший перевіряє її точність і тон, а третій публікує.

### Шаблони багатоагентних систем

Багатоагентні системи можна організувати за кількома шаблонами, які визначають спосіб взаємодії агентів:

  * **Послідовний**: Агенти працюють у заздалегідь визначеному порядку, як на конвеєрі. Результат роботи одного агента стає вхідними даними для наступного.
  * **Паралельний**: Агенти паралельно працюють над різними частинами завдання, а наприкінці їхні результати об’єднуються.
  * **Умовний**: Робочий процес переходить різними шляхами залежно від результату роботи агента, подібно до конструкції if-then-else.

## 2\. Архітектура Workflow у Microsoft Agent Framework

Система робочих процесів Agent Framework — це вдосконалений механізм оркестрації, призначений для керування складною взаємодією між кількома агентами. Вона побудована на архітектурі на основі графів, яка використовує модель виконання [у стилі Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), де обробка відбувається синхронізованими кроками, які називаються «суперкроками».

### Основні компоненти

Архітектура складається з трьох основних частин:

1.  **Виконавці**: Це основні одиниці обробки. У наших прикладах `Agent` є типом виконавця. Кожен виконавець може мати кілька обробників повідомлень, які автоматично викликаються залежно від типу отриманого повідомлення.
2.  **Ребра**: Вони визначають шлях, яким повідомлення передаються між виконавцями. Для ребер можна задати умови, що дає змогу динамічно спрямовувати дані графом робочого процесу.
3.  **Робочий процес**: Цей компонент оркеструє весь процес, керуючи виконавцями, ребрами та загальним перебігом виконання. Він забезпечує обробку повідомлень у правильному порядку та передає потік подій для спостереження.

*Схема основних компонентів системи робочих процесів.*

Ця структура дає змогу створювати надійні та масштабовані застосунки за допомогою базових шаблонів, як-от послідовні ланцюжки, розгалуження/і об’єднання для паралельної обробки та логіка switch-case для умовних потоків.

## 3\. Практичні приклади й аналіз коду

Тепер розгляньмо, як реалізувати різні шаблони робочих процесів за допомогою цього фреймворку. Для кожного прикладу ми розберемо код на Python і .NET.

### Приклад 1: базовий послідовний робочий процес

Це найпростіший шаблон: результат роботи одного агента безпосередньо передається іншому. У нашому сценарії агент готелю `FrontDesk` надає рекомендацію щодо подорожі, яку потім переглядає агент `Concierge` .

*Схема базового робочого процесу «Рецепція —\> консьєрж».*

#### Передумови сценарію

Мандрівник просить порадити, що відвідати в Парижі.

1.  Агент `FrontDesk` рецепції, якого налаштовано на лаконічність, пропонує відвідати музей Лувр.
2.  Агент `Concierge` консьєрж, який віддає перевагу автентичним враженням, отримує цю пропозицію. Він переглядає рекомендацію та надає відгук, пропонуючи більш локальну альтернативу, менш орієнтовану на туристів.

#### Аналіз реалізації на Python

У прикладі на Python ми спершу визначаємо та створюємо двох агентів, кожному з яких задаємо окремі інструкції.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Далі `WorkflowBuilder` використовується для побудови графа. Компонент `front_desk_agent` запускає робочий процес і передає відповідь `reviewer_agent`. Відповідь рецензента стає результатом робочого процесу.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Нарешті, робочий процес запускається з початковим запитом користувача.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Аналіз реалізації

Реалізація на .NET використовує дуже подібну логіку. Спочатку визначаються константи для імен агентів та їхніх інструкцій.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Агенти .NET спільно використовують клієнт Responses, підключений до моделі в проєкті Microsoft Foundry. `WorkflowBuilder` спрямовує рекомендацію від рецепції до рецензента.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

Потім запускається робочий процес із повідомленням користувача, а результати передаються потоком.

### Приклад 2: багатокроковий послідовний робочий процес

Цей шаблон розширює базову послідовність, додаючи більше агентів. Він ідеально підходить для процесів, які потребують кількох етапів удосконалення або перетворення.

#### Передумови сценарію

Користувач просить розрахувати вартість меблів за описом або зображенням вітальні.

1.  **Агент із продажу**: Визначає предмети меблів і складає список.
2.  **Агент із ціноутворення**: Отримує список предметів і надає детальну розбивку цін, зокрема варіанти з бюджетного, середнього та преміального сегментів.
3.  **Агент із формування кошторису**: Отримує список із цінами та оформлює його як офіційний документ із кошторисом у Markdown.

*Схема робочого процесу «Продажі —\> ціноутворення —\> кошторис».*

#### Аналіз реалізації на Python

Визначаються три агенти, кожен зі спеціалізованою роллю. Робочий процес будується за допомогою `add_edge` для створення ланцюжка: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

На вході — текстовий опис кімнати. Кожен агент передає свою відповідь наступному. Відповідь агента з формування кошторису стає результатом робочого процесу.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Аналіз реалізації

Приклад на .NET повторює версію на Python. Створюються три агенти (`salesAgent`, `priceAgent`, `quoteAgent`) . Компонент `WorkflowBuilder` послідовно з’єднує їх.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

Повідомлення користувача формується з даних зображення (у вигляді байтів) і текстового запиту. Метод `InProcessExecution.RunStreamingAsync` запускає робочий процес, а кінцевий результат отримується з потоку.

### Приклад 3: паралельний робочий процес

Цей шаблон використовують, коли завдання можна виконувати одночасно, щоб заощадити час. Він передбачає «розгалуження» до кількох агентів і «об’єднання» результатів.

#### Передумови сценарію

Користувач просить спланувати подорож до Сіетла.

1.  **Диспетчер (Розгалуження)**: Запит користувача одночасно надсилається двом агентам.
2.  **Агент-дослідник**: Досліджує туристичні місця, погоду та важливі аспекти подорожі до Сіетла в грудні.
3.  **Агент із планування**: Самостійно створює докладний план подорожі на кожен день.
4.  **Агрегатор (Об’єднання)**: Результати роботи дослідника та планувальника збираються й подаються разом як кінцева відповідь.

*Схема паралельного робочого процесу дослідника й планувальника.*

#### Аналіз реалізації на Python

У ноутбуці використовується `InputDispatcher` виконавець, щоб надіслати однаковий запит обом агентам. `WorkflowBuilder` потім розгалужує це повідомлення та призначає обох агентів виконавцями виводу:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Обидва агенти незалежно отримують початковий запит. Планувальник створює план подорожі на основі цього запиту; у цьому графі він не може використовувати відповідь дослідника. Передавайте вихідні події робочого процесу потоком, щоб позначити кожну відповідь відповідно до її `event.executor_id`; порядок завершення може змінюватися, тому не визначайте значення за позицією відповіді.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Якщо планувальник має використовувати результати дослідника, скористайтеся послідовним ребром замість розгалуження:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

У послідовному графі результат дослідника передається планувальнику до початку його роботи. Дивіться [приклад послідовного робочого процесу](#case-2-multi-step-sequential-workflow) щоб ознайомитися із цим шаблоном.

#### .NET (C\#) Аналіз реалізації

У .NET цей шаблон потребує чіткішого визначення. Створюються власні виконавці (`ConcurrentStartExecutor` та `ConcurrentAggregationExecutor`) для обробки логіки розгалуження й об’єднання.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

Компонент `WorkflowBuilder` потім використовує `AddFanOutEdge` і `AddFanInBarrierEdge` для побудови графа з цими власними виконавцями й агентами.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Приклад 4: умовний робочий процес

Умовні робочі процеси додають логіку розгалуження, що дає системі змогу обирати різні шляхи на основі проміжних результатів.

#### Передумови сценарію

Цей робочий процес автоматизує створення та публікацію технічного навчального посібника.

1.  **Агент-євангеліст**: Пише чернетку навчального посібника на основі заданого плану й URL-адрес.
2.  **Агент-рецензент контенту**: Переглядає чернетку та перевіряє, чи перевищує кількість слів 200.
3.  **Умовне розгалуження**:
      * **Якщо схвалено (`Yes`)**: Робочий процес переходить до `Publisher-Agent`.
      * **Якщо відхилено (`No`)**: Робочий процес зупиняється та виводить причину відхилення.
4.  **Агент-публікатор**: Якщо чернетку схвалено, цей агент зберігає вміст у файлі Markdown.

#### Аналіз реалізації на Python

У цьому прикладі для реалізації умовної логіки використовується власна функція `select_targets`. Її передають до `add_multi_selection_edge_group` і вона спрямовує робочий процес відповідно до поля `review_result` у відповіді рецензента.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Для розбору JSON-виводу агентів і перетворення його на об’єкти зі строго визначеними типами, які може перевіряти функція вибору, використовуються власні виконавці, як-от `to_reviewer_result` .

#### .NET (C\#) Аналіз реалізації

У .NET автор чернетки використовує підключення Grounding with Bing Search проєкту. Структурована відповідь рецензента стає `ReviewResult`; типізовані умови ребер вибирають публікатор Code Interpreter або повідомлення про потребу в доопрацюванні.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Лише `Yes` передається до `publishExecutor`; `No` надсилає причину й чернетку на доопрацювання. Виконавець-рецензент відхиляє будь-яке інше значення.

## Висновок

Microsoft Agent Framework Workflow надає надійну й гнучку основу для оркестрації складних багатоагентних систем. Завдяки архітектурі на основі графів і основним компонентам розробники можуть проєктувати та реалізовувати складні робочі процеси на Python і .NET. Незалежно від того, чи потребує ваш застосунок простої послідовної обробки, паралельного виконання або динамічної умовної логіки, цей фреймворк пропонує інструменти для створення потужних, масштабованих і типобезпечних рішень на основі ШІ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->