# Створення мультиагентних застосунків за допомогою Microsoft Agent Framework Workflow

Цей посібник допоможе вам розібратися в мультиагентних застосунках і створити їх за допомогою Microsoft Agent Framework. Ми розглянемо основні поняття мультиагентних систем, докладніше вивчимо архітектуру компонента Workflow цього фреймворку та розберемо практичні приклади різних шаблонів робочих процесів для Python і .NET.

### Попередні вимоги Microsoft Foundry для умовного робочого процесу

Для умовного робочого процесу з уроку 8 потрібен проєкт Foundry із розгортанням, яке підтримує Responses API, структурований вивід і вбудовані інструменти з прикладу. Також потрібен платний ресурс **Grounding with Bing Search**, підключений до проєкту. Для автентифікованої особи потрібна роль **Foundry User** у проєкті та дозвіл на використання підключення Bing. Попросіть адміністратора проєкту з роллю **Foundry Project Manager** створити або змінити підключення. Щоб налаштувати вхід до Azure і підключення, дотримуйтеся вказівок у [Налаштуванні курсу](../../../00-course-setup/README.md).

## 1\. Розуміння мультиагентних систем

Агент ШІ — це система, можливості якої виходять за межі можливостей звичайної великої мовної моделі (LLM). Вона може сприймати середовище, ухвалювати рішення та виконувати дії для досягнення певних цілей. Мультиагентна система складається з кількох таких агентів, які співпрацюють над розв’язанням завдання, з яким одному агенту було б важко або неможливо впоратися самостійно.

### Типові сценарії застосування

  * **Розв’язання складних проблем**: розбиття великого завдання (наприклад, планування корпоративного заходу) на менші підзавдання, які виконують спеціалізовані агенти (наприклад, агент із бюджету, агент із логістики та агент із маркетингу).
  * **Віртуальні помічники**: головний агент-помічник делегує такі завдання, як планування розкладу, пошук інформації та бронювання, іншим спеціалізованим агентам.
  * **Автоматизоване створення контенту**: робочий процес, у якому один агент створює чернетку контенту, інший перевіряє її точність і тон, а третій публікує її.

### Шаблони мультиагентних систем

Мультиагентні системи можна організувати за кількома шаблонами, які визначають спосіб їхньої взаємодії:

  * **Послідовний**: агенти працюють у заздалегідь визначеному порядку, наче на конвеєрі. Вихідні дані одного агента стають вхідними даними наступного.
  * **Паралельний**: агенти паралельно працюють над різними частинами завдання, а наприкінці їхні результати об’єднуються.
  * **Умовний**: робочий процес обирає різні шляхи залежно від вихідних даних агента, подібно до оператора if-then-else.

## 2\. Архітектура Workflow у Microsoft Agent Framework

Система робочих процесів Agent Framework — це вдосконалений механізм оркестрації, призначений для керування складною взаємодією між кількома агентами. Вона побудована на архітектурі на основі графів і використовує [модель виконання в стилі Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), у якій обробка відбувається синхронізованими кроками, що називаються «суперкроками».

### Основні компоненти

Архітектура складається з трьох основних частин:

1.  **Виконавці**: це основні одиниці обробки. У наших прикладах `Agent` є різновидом виконавця. Кожен виконавець може мати кілька обробників повідомлень, які викликаються автоматично залежно від типу отриманого повідомлення.
2.  **Ребра**: вони визначають шлях, яким повідомлення передаються між виконавцями. Ребра можуть мати умови, що забезпечує динамічне спрямування даних через граф робочого процесу.
3.  **Робочий процес**: цей компонент оркеструє весь процес, керуючи виконавцями, ребрами та загальним перебігом виконання. Він забезпечує обробку повідомлень у правильному порядку та передає потік подій для спостереження за процесом.

*Схема основних компонентів системи робочих процесів.*

Ця структура дає змогу створювати надійні й масштабовані застосунки за допомогою базових шаблонів, як-от послідовні ланцюжки, розгалуження та об’єднання для паралельної обробки, а також логіка switch-case для умовних потоків.

## 3\. Практичні приклади й аналіз коду

Тепер розгляньмо, як реалізувати різні шаблони робочих процесів за допомогою цього фреймворку. Для кожного прикладу ми розглянемо код Python і .NET.

### Приклад 1: базовий послідовний робочий процес

Це найпростіший шаблон, у якому вихідні дані одного агента безпосередньо передаються іншому. У нашому сценарії агент готелю `FrontDesk` надає рекомендацію щодо подорожі, а потім її перевіряє агент `Concierge`.

*Схема базового робочого процесу FrontDesk -\> Concierge.*

#### Опис сценарію

Мандрівник просить порадити, що відвідати в Парижі.

1.  Агент `FrontDesk`, якого налаштовано на лаконічність, пропонує відвідати музей Лувр.
2.  Агент `Concierge`, який надає перевагу автентичним враженням, отримує цю пропозицію. Він перевіряє рекомендацію та надає відгук, пропонуючи більш локальну й менш туристичну альтернативу.

#### Аналіз реалізації на Python

У прикладі на Python спочатку визначаємо й створюємо двох агентів, кожному з яких надаємо окремі інструкції.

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

Далі для побудови графа використовується `WorkflowBuilder`. `front_desk_agent` задається як початкова точка, і створюється ребро, яке з’єднує його вихідні дані з `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Нарешті, робочий процес виконується з початковим запитом користувача.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Аналіз реалізації на .NET (C\#)

Реалізація на .NET використовує дуже схожу логіку. Спочатку визначаються константи для імен та інструкцій агентів.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Агенти .NET використовують спільний клієнт Responses, підключений до моделі в проєкті Microsoft Foundry. `WorkflowBuilder` спрямовує рекомендацію від стійки реєстрації рецензенту.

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

Потім робочий процес запускається з повідомленням користувача, а результати передаються потоком.

### Приклад 2: багатокроковий послідовний робочий процес

Цей шаблон розширює базову послідовність, додаючи більше агентів. Він ідеально підходить для процесів, які потребують кількох етапів уточнення або перетворення.

#### Опис сценарію

Користувач надає зображення вітальні та просить розрахувати вартість меблів.

1.  **Агент із продажу**: визначає меблі на зображенні та складає список.
2.  **Агент із ціноутворення**: отримує список предметів і надає докладний розрахунок вартості, зокрема бюджетні, середні та преміумваріанти.
3.  **Агент із підготовки кошторису**: отримує список із цінами та оформлює його як офіційний документ із кошторисом у Markdown.

*Схема робочого процесу Sales -\> Price -\> Quote.*

#### Аналіз реалізації на Python

Визначаються три агенти, кожен зі спеціалізованою роллю. Робочий процес будується за допомогою `add_edge`, щоб створити ланцюжок: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Вхідними даними є `ChatMessage`, що містить текст і URI зображення. Фреймворк передає вихідні дані кожного агента наступному в послідовності, доки не буде сформовано остаточний кошторис.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### Аналіз реалізації на .NET (C\#)

Приклад на .NET повторює версію на Python. Створюються три агенти (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` з’єднує їх послідовно.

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

Повідомлення користувача створюється з даних зображення (у вигляді байтів) і текстового запиту. Метод `InProcessExecution.RunStreamingAsync` запускає робочий процес, а кінцевий результат отримується з потоку.

### Приклад 3: паралельний робочий процес

Цей шаблон використовується, коли завдання можна виконувати одночасно, щоб заощадити час. Він передбачає «розгалуження» до кількох агентів і «об’єднання» їхніх результатів.

#### Опис сценарію

Користувач просить спланувати поїздку до Сієтла.

1.  **Диспетчер (розгалуження)**: запит користувача одночасно надсилається двом агентам.
2.  **Агент-дослідник**: досліджує пам’ятки, погоду та важливі моменти для поїздки до Сієтла в грудні.
3.  **Агент-планувальник**: самостійно створює докладний маршрут подорожі на кожен день.
4.  **Агрегатор (об’єднання)**: вихідні дані дослідника й планувальника збираються та подаються разом як остаточний результат.

*Схема паралельного робочого процесу з дослідником і планувальником.*

#### Аналіз реалізації на Python

У блокноті використовується виконавець `InputDispatcher`, щоб надіслати той самий запит обом агентам. Потім `WorkflowBuilder` розгалужує це повідомлення та визначає обох агентів як виконавців, що формують вихідні дані:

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

Обидва агенти незалежно отримують початковий запит. Планувальник створює маршрут на основі цього запиту; у цьому графі він не може використовувати відповідь дослідника. Передавайте події вихідних даних робочого процесу потоком і позначайте кожну відповідь її `event.executor_id`; порядок завершення може змінюватися, тому не визначайте значення за позицією відповіді.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Якщо планувальник має використовувати результати дослідника, замість розгалуження використайте послідовне ребро:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Послідовний граф передає вихідні дані дослідника планувальнику, перш ніж той почне роботу. Шаблон див. у [прикладі послідовного робочого процесу](#case-2-multi-step-sequential-workflow).

#### Аналіз реалізації на .NET (C\#)

У .NET цей шаблон потребує чіткішого визначення. Створюються власні виконавці (`ConcurrentStartExecutor` і `ConcurrentAggregationExecutor`), щоб реалізувати логіку розгалуження й об’єднання.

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

Потім `WorkflowBuilder` використовує `AddFanOutEdge` і `AddFanInBarrierEdge`, щоб побудувати граф із цими власними виконавцями та агентами.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Приклад 4: умовний робочий процес

Умовні робочі процеси додають логіку розгалуження, завдяки чому система може обирати різні шляхи на основі проміжних результатів.

#### Опис сценарію

Цей робочий процес автоматизує створення та публікацію технічного посібника.

1.  **Агент-євангеліст**: пише чернетку посібника на основі наданого плану та URL-адрес.
2.  **Агент-рецензент контенту**: перевіряє чернетку. Він перевіряє, чи перевищує кількість слів 200.
3.  **Умовне розгалуження**:
      * **Якщо схвалено (`Yes`)**: робочий процес переходить до `Publisher-Agent`.
      * **Якщо відхилено (`No`)**: робочий процес зупиняється та виводить причину відхилення.
4.  **Агент-публікатор**: якщо чернетку схвалено, цей агент зберігає вміст у файл Markdown.

#### Аналіз реалізації на Python

У цьому прикладі для реалізації умовної логіки використовується власна функція `select_targets`. Її передають у `add_multi_selection_edge_group`, і вона спрямовує робочий процес на основі поля `review_result` з результату рецензента.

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

Власні виконавці, як-от `to_reviewer_result`, використовуються для аналізу JSON-виводу агентів і перетворення його на об’єкти зі строгими типами, які може перевірити функція вибору.

#### Аналіз реалізації на .NET (C\#)

У .NET автор чернетки використовує підключення Grounding with Bing Search проєкту. Структурована відповідь рецензента стає `ReviewResult`; типізовані умови ребер обирають публікатор Code Interpreter або повідомлення про необхідність доопрацювання.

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

Лише `Yes` переходить до `publishExecutor`; `No` надсилає причину й чернетку на доопрацювання. Виконавець рецензування відхиляє будь-яке інше значення.

## Висновок

Microsoft Agent Framework Workflow забезпечує надійну й гнучку основу для оркестрації складних мультиагентних систем. Використовуючи архітектуру на основі графів і основні компоненти, розробники можуть проєктувати та реалізовувати складні робочі процеси як на Python, так і на .NET. Незалежно від того, чи потребує ваш застосунок простої послідовної обробки, паралельного виконання або динамічної умовної логіки, фреймворк надає інструменти для створення потужних, масштабованих рішень на основі ШІ з безпечною типізацією.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->