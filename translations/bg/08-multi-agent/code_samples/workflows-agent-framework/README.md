# Изграждане на приложения с множество агенти с помощта на Microsoft Agent Framework Workflow

Този урок ще ви преведе през разбирането и изграждането на приложения с множество агенти с помощта на Microsoft Agent Framework. Ще разгледаме основните концепции на системите с множество агенти, ще се запознаем подробно с архитектурата на компонента Workflow на рамката и ще преминем през практически примери на Python и .NET за различни модели на работни потоци.

### Предварителни изисквания за Microsoft Foundry за условния работен поток

Условният работен поток от урок 8 изисква проект във Foundry с разполагане, което поддържа Responses API, структуриран изход и вградените инструменти на примера. Освен това е необходим платен ресурс **Grounding with Bing Search** , свързан с проекта. Влязлата в системата самоличност трябва да има ролята **Foundry User** в проекта и разрешение за използване на връзката с Bing. Помолете администратор на проекта с ролята **Foundry Project Manager** да създаде или промени връзката. Следвайте инструкциите в [Настройка на курса](../../../00-course-setup/README.md) за влизане в Azure и настройване на връзката.

## 1\. Разбиране на системите с множество агенти

AI агентът е система, която надхвърля възможностите на стандартен голям езиков модел (LLM). Той може да възприема средата си, да взема решения и да предприема действия за постигане на конкретни цели. Системата с множество агенти включва няколко такива агента, които си сътрудничат за решаването на проблем, с който един агент трудно или изобщо не би могъл да се справи сам.

### Често срещани сценарии за приложения

  * **Решаване на сложни проблеми**: Разбиване на голяма задача ((напр. планиране на фирмено събитие)) на по-малки подзадачи, изпълнявани от специализирани агенти ((напр. агент за бюджет, агент за логистика, агент за маркетинг)).
  * **Виртуални асистенти**: Основен агент асистент възлага задачи като планиране, проучване и резервации на други специализирани агенти.
  * **Автоматизирано създаване на съдържание**: Работен поток, в който един агент изготвя съдържание, друг го преглежда за точност и тон, а трети го публикува.

### Модели с множество агенти

Системите с множество агенти могат да бъдат организирани по няколко модела, които определят начина им на взаимодействие:

  * **Последователен**: Агентите работят в предварително зададен ред, подобно на поточна линия. Резултатът от един агент става вход за следващия.
  * **Едновременен**: Агентите работят паралелно по различни части на дадена задача, а резултатите им се обединяват накрая.
  * **Условен**: Работният поток следва различни пътища в зависимост от резултата на даден агент, подобно на оператор if-then-else.

## 2\. Архитектурата на Workflow в Microsoft Agent Framework

Системата за работни потоци на Agent Framework е усъвършенствана машина за оркестрация, предназначена да управлява сложни взаимодействия между множество агенти. Тя е изградена върху архитектура, базирана на графи, която използва [модел на изпълнение в стил Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), при който обработката се извършва на синхронизирани стъпки, наречени „суперстъпки“.

### Основни компоненти

Архитектурата се състои от три основни части:

1.  **Изпълнители**: Това са основните единици за обработка. В примерите ни един `Agent` е вид изпълнител. Всеки изпълнител може да има множество обработчици на съобщения, които се извикват автоматично според типа на полученото съобщение.
2.  **Ребра**: Те определят пътя, по който съобщенията се придвижват между изпълнителите. Ребрата могат да имат условия, което позволява динамично маршрутизиране на информацията в графа на работния поток.
3.  **Работен поток**: Този компонент оркестрира целия процес, като управлява изпълнителите, ребрата и цялостния поток на изпълнение. Той гарантира, че съобщенията се обработват в правилния ред, и изпраща поточно събития за наблюдаемост.

*Диаграма, илюстрираща основните компоненти на системата за работни потоци.*

Тази структура позволява изграждането на надеждни и мащабируеми приложения с помощта на основни модели като последователни вериги, разклоняване/и обединяване за паралелна обработка, както и логика от типа switch-case за условни потоци.

## 3\. Практически примери и анализ на кода

Сега нека разгледаме как да реализираме различни модели на работни потоци с помощта на рамката. За всеки пример ще разгледаме код както на Python, така и на .NET.

### Случай 1: Основен последователен работен поток

Това е най-простият модел, при който резултатът на един агент се предава директно на друг. В нашия сценарий хотелски `FrontDesk` агент дава препоръка за пътуването, която след това се преглежда от агент `Concierge` .

*Диаграма на основния работен поток FrontDesk –\> Concierge.*

#### Предистория на сценария

Пътуващ пита за препоръка в Париж.

1.  Агентът `FrontDesk` е създаден с цел краткост и предлага посещение на музея Лувър.
2.  Агентът `Concierge` , който поставя автентичните преживявания на първо място, получава тази препоръка. Той я преглежда и дава обратна връзка, като предлага по-местна и по-малко туристическа алтернатива.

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

След това `WorkflowBuilder` се използва за изграждане на графа. Компонентът `front_desk_agent` стартира работния поток и предава отговора си на `reviewer_agent`. Отговорът на рецензента е изходът на работния поток.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Накрая работният поток се изпълнява с първоначалната заявка на потребителя.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) анализ на реализацията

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

Агентите в .NET споделят клиент Responses, базиран на модел от проекта Microsoft Foundry. `WorkflowBuilder` насочва препоръката на рецепцията към рецензента.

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

След това работният поток се изпълнява със съобщението на потребителя, а резултатите се предават поточно.

### Случай 2: Многоетапен последователен работен поток

Този модел разширява основната последователност, като включва повече агенти. Той е подходящ за процеси, които изискват няколко етапа на прецизиране или трансформиране.

#### Предистория на сценария

Потребител иска оферта за мебели въз основа на описание или изображение на дневна.

1.  **Търговски агент**: Идентифицира мебелите и създава списък.
2.  **Агент за цени**: Получава списъка с артикулите и изготвя подробна разбивка на цените, включително бюджетни, среден клас и премиум варианти.
3.  **Агент за оферти**: Получава списъка с цени и го оформя като официален документ с оферта във формат Markdown.

*Диаграма на работния поток Търговски агент –\> Агент за цени –\> Агент за оферти.*

#### Анализ на реализацията на Python

Дефинирани са три агента, всеки със специализирана роля. Работният поток се изгражда с помощта на `add_edge` за създаване на верига: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Входът е текстово описание на стаята. Всеки агент предава отговора си на следващия. Отговорът на агента за оферти е изходът на работния поток.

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

#### .NET (C\#) анализ на реализацията

Примерът на .NET повтаря версията на Python. Създават се три агента (`salesAgent`, `priceAgent`, `quoteAgent`) . Компонентът `WorkflowBuilder` ги свързва последователно.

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

Съобщението на потребителя се създава с данните на изображението (като байтове) и текстовата заявка. Методът `InProcessExecution.RunStreamingAsync` стартира работния поток, а крайният изход се улавя от потока.

### Случай 3: Едновременен работен поток

Този модел се използва, когато задачите могат да се изпълняват едновременно, за да се спести време. Той включва разклоняване към множество агенти и обединяване на резултатите.

#### Предистория на сценария

Потребител иска да планира пътуване до Сиатъл.

1.  **Диспечер (Разклоняване)**: Заявката на потребителя се изпраща едновременно до два агента.
2.  **Агент за проучване**: Проучва забележителностите, времето и основните съображения за пътуване до Сиатъл през декември.
3.  **Агент за планиране**: Самостоятелно създава подробен маршрут за пътуването ден по ден.
4.  **Агрегатор (Обединяване)**: Изходите от агента за проучване и агента за планиране се събират и представят заедно като краен резултат.

*Диаграма на едновременния работен поток с агентите за проучване и планиране.*

#### Анализ на реализацията на Python

Бележникът използва `InputDispatcher` изпълнител, за да изпрати една и съща заявка до двата агента. `WorkflowBuilder` след това разпраща това съобщение и задава двата агента като изходни изпълнители:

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

И двата агента получават първоначалната заявка независимо един от друг. Агентът за планиране създава маршрут въз основа на тази заявка; в този граф той не може да използва отговора на агента за проучване. Предавайте поточно събитията за изхода на работния поток, за да обозначите всеки отговор с неговия `event.executor_id`; редът на завършване може да варира, затова не приписвайте значение на позицията на отговора.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ако агентът за планиране трябва да използва резултатите от проучването, използвайте последователно ребро вместо разклоняване:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Последователният граф предава изхода на агента за проучване към агента за планиране, преди последният да се изпълни. Вижте [примера за последователен работен поток](#case-2-multi-step-sequential-workflow) за този модел.

#### .NET (C\#) анализ на реализацията

В .NET този модел изисква по-изрично дефиниране. Създават се персонализирани изпълнители (`ConcurrentStartExecutor` и `ConcurrentAggregationExecutor`) , които обработват логиката за разклоняване и обединяване.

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

След това `WorkflowBuilder` използва `AddFanOutEdge` и `AddFanInBarrierEdge` за изграждане на графа с тези персонализирани изпълнители и агентите.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Случай 4: Условен работен поток

Условните работни потоци въвеждат логика за разклоняване, която позволява на системата да следва различни пътища въз основа на междинните резултати.

#### Предистория на сценария

Този работен поток автоматизира създаването и публикуването на технически урок.

1.  **Агент евангелист**: Изготвя чернова на урока въз основа на зададен план и URL адреси.
2.  **Агент за преглед на съдържание**: Преглежда черновата. Проверява дали броят на думите надхвърля 200.
3.  **Условен клон**:
      * **При одобрение (`Yes`)**: Работният поток продължава към `Publisher-Agent`.
      * **При отхвърляне (`No`)**: Работният поток спира и извежда причината за отхвърлянето.
4.  **Агент за публикуване**: Ако черновата бъде одобрена, този агент записва съдържанието във файл Markdown.

#### Анализ на реализацията на Python

В този пример се използва персонализирана функция `select_targets`, за да се реализира условната логика. Тази функция се предава на `add_multi_selection_edge_group` и насочва работния поток въз основа на полето `review_result` от изхода на рецензента.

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

Персонализирани изпълнители като `to_reviewer_result` се използват за анализ на JSON изхода от агентите и преобразуването му в строго типизирани обекти, които функцията за избор може да проверява.

#### .NET (C\#) анализ на реализацията

В .NET авторът на черновата използва връзка Grounding with Bing Search на проекта. Структурираният отговор на рецензента се преобразува в `ReviewResult`; типизираните условия на ребрата избират издателя Code Interpreter или известието за преработка.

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

Само `Yes` се изпълнява; `publishExecutor`; `No` изпраща причината и черновата обратно за преработка. Изпълнителят за преглед отхвърля всяка друга стойност.

## Заключение

Microsoft Agent Framework Workflow осигурява надеждна и гъвкава основа за оркестриране на сложни системи с множество агенти. Използвайки архитектурата, базирана на графи, и основните ѝ компоненти, разработчиците могат да проектират и реализират усъвършенствани работни потоци както на Python, така и на .NET. Независимо дали приложението ви изисква проста последователна обработка, паралелно изпълнение или динамична условна логика, рамката предлага инструментите за изграждане на мощни, мащабируеми и типобезопасни решения, задвижвани от изкуствен интелект.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->