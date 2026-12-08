# Създаване на многоагентни приложения с Microsoft Agent Framework Workflow

Този урок ще ви преведе през разбирането и създаването на многоагентни приложения с помощта на Microsoft Agent Framework. Ще разгледаме основните концепции на многоагентните системи, ще се запознаем подробно с архитектурата на компонента Workflow на рамката и ще преминем през практически примери на Python и .NET за различни модели на работен поток.

### Предварителни изисквания за Microsoft Foundry за условния работен поток

Условният работен поток от урок 8 изисква проект на Foundry с внедряване, което поддържа Responses API, структуриран изход и вградените инструменти на примера. Необходим е и платен ресурс **Grounding with Bing Search**, свързан с проекта. Влязлата в системата самоличност трябва да има ролята **Foundry User** в проекта и разрешение за използване на връзката с Bing. Помолете администратор на проекта с ролята **Foundry Project Manager** да създаде или промени връзката. Следвайте инструкциите в [Настройка на курса](../../../00-course-setup/README.md) за влизане в Azure и настройка на връзката.

## 1\. Разбиране на многоагентните системи

AI агентът е система, която надхвърля възможностите на стандартен голям езиков модел (LLM). Той може да възприема средата си, да взема решения и да предприема действия за постигане на конкретни цели. Многоагентната система включва няколко такива агента, които си сътрудничат за решаване на проблем, с който един агент трудно би се справил сам или не би могъл да се справи изобщо.

### Често срещани сценарии за приложения

  * **Решаване на сложни проблеми**: Разбиване на голяма задача (напр. планиране на общофирмено събитие) на по-малки подзадачи, изпълнявани от специализирани агенти (напр. агент за бюджетиране, агент за логистика, агент за маркетинг).
  * **Виртуални асистенти**: Главен асистент-агент, който възлага задачи като планиране, проучване и резервации на други специализирани агенти.
  * **Автоматизирано създаване на съдържание**: Работен поток, в който един агент създава чернова на съдържанието, друг проверява точността и тона му, а трети го публикува.

### Модели за многоагентни системи

Многоагентните системи могат да бъдат организирани по няколко модела, които определят начина им на взаимодействие:

  * **Последователен**: Агентите работят в предварително зададен ред, подобно на поточна линия. Изходът на единия агент става вход за следващия.
  * **Паралелен**: Агентите работят едновременно върху различни части от дадена задача, а резултатите им се обединяват накрая.
  * **Условен**: Работният поток следва различни пътища в зависимост от изхода на даден агент, подобно на оператор if-then-else.

## 2\. Архитектура на Microsoft Agent Framework Workflow

Системата за работни потоци на Agent Framework е усъвършенстван механизъм за оркестрация, предназначен да управлява сложни взаимодействия между множество агенти. Тя се основава на архитектура с графи, която използва [модел на изпълнение в стил Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), при който обработката се извършва в синхронизирани стъпки, наречени „суперстъпки“.

### Основни компоненти

Архитектурата се състои от три основни части:

1.  **Изпълнители**: Това са основните единици за обработка. В нашите примери `Agent` е вид изпълнител. Всеки изпълнител може да има множество обработчици на съобщения, които се извикват автоматично въз основа на типа на полученото съобщение.
2.  **Ребра**: Те определят пътя, по който съобщенията се предават между изпълнителите. Ребрата могат да имат условия, които позволяват динамично маршрутизиране на информацията през графа на работния поток.
3.  **Работен поток**: Този компонент оркестрира целия процес, като управлява изпълнителите, ребрата и общия поток на изпълнение. Той гарантира, че съобщенията се обработват в правилния ред, и поточно предава събития за наблюдаемост.

*Диаграма, илюстрираща основните компоненти на системата за работни потоци.*

Тази структура позволява създаването на надеждни и мащабируеми приложения с помощта на основни модели като последователни вериги, разклоняване и обединяване за паралелна обработка и логика тип switch-case за условни потоци.

## 3\. Практически примери и анализ на кода

Сега нека разгледаме как да реализираме различни модели на работен поток с помощта на рамката. За всеки пример ще разгледаме код на Python и .NET.

### Случай 1: Основен последователен работен поток

Това е най-простият модел, при който изходът на един агент се предава директно на друг. Нашият сценарий включва хотелски агент `FrontDesk`, който прави препоръка за пътуване, след което тя се преглежда от агент `Concierge`.

*Диаграма на основния работен поток FrontDesk -\> Concierge.*

#### Предистория на сценария

Пътуващ иска препоръка за Париж.

1.  Агентът `FrontDesk`, създаден да отговаря кратко, предлага посещение на музея Лувър.
2.  Агентът `Concierge`, който отдава приоритет на автентичните преживявания, получава това предложение. Той преглежда препоръката и дава обратна връзка, като предлага по-местна и по-малко туристическа алтернатива.

#### Анализ на реализацията на Python

В примера на Python първо дефинираме и създаваме двата агента, всеки със специфични инструкции.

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

След това `WorkflowBuilder` се използва за създаване на графа. `front_desk_agent` е зададен като начална точка и се създава ребро, което свързва изхода му с `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Накрая работният поток се изпълнява с първоначалната подкана на потребителя.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Анализ на реализацията на .NET (C\#)

Реализацията на .NET следва много сходна логика. Първо се дефинират константи за имената и инструкциите на агентите.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Агентите на .NET споделят клиент Responses, базиран на модел от проекта Microsoft Foundry. `WorkflowBuilder` насочва препоръката от рецепцията към проверяващия.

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

След това работният поток се изпълнява със съобщението на потребителя, а резултатите се предават поточно обратно.

### Случай 2: Многоетапен последователен работен поток

Този модел разширява основната последователност, като включва повече агенти. Той е подходящ за процеси, които изискват множество етапи на доусъвършенстване или трансформация.

#### Предистория на сценария

Потребител предоставя изображение на хол и иска оферта за мебели.

1.  **Агент по продажбите**: Идентифицира мебелите на изображението и създава списък.
2.  **Агент по ценообразуването**: Получава списъка с артикули и предоставя подробна разбивка на цените, включително бюджетни, среден клас и премиум варианти.
3.  **Агент за оферти**: Получава списъка с цени и го оформя като официален документ с оферта във формат Markdown.

*Диаграма на работния поток Продажби -\> Цени -\> Оферта.*

#### Анализ на реализацията на Python

Дефинират се три агента, всеки със специализирана роля. Работният поток се създава с помощта на `add_edge`, за да се изгради верига: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Входът е `ChatMessage`, който включва както текст, така и URI на изображението. Рамката се грижи за предаването на изхода на всеки агент към следващия в поредицата, докато не бъде генерирана окончателната оферта.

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

#### Анализ на реализацията на .NET (C\#)

Примерът на .NET отразява версията на Python. Създават се три агента (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` ги свързва последователно.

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

Съобщението на потребителя се създава както с данните на изображението (като байтове), така и с текстовата подкана. Методът `InProcessExecution.RunStreamingAsync` стартира работния поток, а окончателният изход се получава от потока.

### Случай 3: Паралелен работен поток

Този модел се използва, когато задачите могат да се изпълняват едновременно, за да се спести време. Той включва „разклоняване“ към множество агенти и „обединяване“, за да се съберат резултатите.

#### Предистория на сценария

Потребител иска да планира пътуване до Сиатъл.

1.  **Диспечер (разклоняване)**: Заявката на потребителя се изпраща едновременно до два агента.
2.  **Агент-изследовател**: Проучва забележителностите, времето и важните съображения за пътуване до Сиатъл през декември.
3.  **Агент-планировчик**: Самостоятелно създава подробен маршрут за пътуване ден по ден.
4.  **Обединител (обединяване)**: Изходите както на изследователя, така и на планировчика се събират и представят заедно като окончателен резултат.

*Диаграма на паралелния работен поток на изследователя и планировчика.*

#### Анализ на реализацията на Python

Бележникът използва изпълнител `InputDispatcher`, за да изпрати една и съща заявка и до двата агента. След това `WorkflowBuilder` разклонява това съобщение и задава двата агента като изпълнители на изхода:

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

И двата агента получават първоначалната заявка независимо един от друг. Планировчикът създава маршрут въз основа на тази заявка; в този граф той не може да използва отговора на изследователя. Предавайте поточно изходните събития на работния поток, за да обозначите всеки отговор с неговия `event.executor_id`; редът на завършване може да варира, затова не придавайте значение на позицията на отговора.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ако планировчикът трябва да използва констатациите на изследователя, използвайте последователно ребро вместо разклоняване:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Последователният граф предава изхода на изследователя към планировчика, преди планировчикът да започне работа. Вижте [примера за последователен работен поток](#case-2-multi-step-sequential-workflow) за този модел.

#### Анализ на реализацията на .NET (C\#)

В .NET този модел изисква по-изрично дефиниране. Създават се персонализирани изпълнители (`ConcurrentStartExecutor` и `ConcurrentAggregationExecutor`), които обработват логиката за разклоняване и обединяване.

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

След това `WorkflowBuilder` използва `AddFanOutEdge` и `AddFanInBarrierEdge`, за да създаде графа с тези персонализирани изпълнители и агентите.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Случай 4: Условен работен поток

Условните работни потоци въвеждат логика за разклоняване, която позволява на системата да поема различни пътища въз основа на междинни резултати.

#### Предистория на сценария

Този работен поток автоматизира създаването и публикуването на техническо ръководство.

1.  **Агент-евангелист**: Пише чернова на ръководството въз основа на даден план и URL адреси.
2.  **Агент за преглед на съдържанието**: Преглежда черновата. Проверява дали броят на думите надвишава 200.
3.  **Условен клон**:
      * **Ако е одобрена (`Yes`)**: Работният поток продължава към `Publisher-Agent`.
      * **Ако е отхвърлена (`No`)**: Работният поток спира и извежда причината за отхвърлянето.
4.  **Агент-публикуващ**: Ако черновата е одобрена, този агент записва съдържанието във файл Markdown.

#### Анализ на реализацията на Python

Този пример използва персонализирана функция `select_targets` за реализиране на условната логика. Тази функция се предава на `add_multi_selection_edge_group` и насочва работния поток въз основа на полето `review_result` в изхода на проверяващия.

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

Персонализирани изпълнители като `to_reviewer_result` се използват за разбор на JSON изхода от агентите и преобразуването му в обекти със строг тип, които функцията за избор може да проверява.

#### Анализ на реализацията на .NET (C\#)

В .NET съставителят на черновата използва връзка Grounding with Bing Search на проекта. Структурираният отговор на проверяващия се превръща в `ReviewResult`; условията на типизираните ребра избират издателя с Code Interpreter или известието за редакция.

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

Само `Yes` достига до `publishExecutor`; `No` изпраща причината и черновата обратно за редакция. Изпълнителят за преглед отхвърля всяка друга стойност.

## Заключение

Microsoft Agent Framework Workflow предоставя надеждна и гъвкава основа за оркестриране на сложни многоагентни системи. Като използват архитектурата му, базирана на графи, и основните му компоненти, разработчиците могат да проектират и реализират усъвършенствани работни потоци както на Python, така и на .NET. Независимо дали приложението ви изисква проста последователна обработка, паралелно изпълнение или динамична условна логика, рамката предлага инструментите за създаване на мощни, мащабируеми и типобезопасни решения с изкуствен интелект.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->