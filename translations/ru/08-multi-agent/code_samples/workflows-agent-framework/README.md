# Создание мультиагентных приложений с помощью Microsoft Agent Framework Workflow

В этом руководстве вы узнаете, как устроены мультиагентные приложения на базе Microsoft Agent Framework и как их создавать. Мы рассмотрим основные понятия мультиагентных систем, изучим архитектуру компонента Workflow и разберём практические примеры различных шаблонов рабочих процессов на Python и .NET.

### Предварительные требования Microsoft Foundry для условного рабочего процесса

Для условного рабочего процесса из урока 8 требуется проект Foundry с развёртыванием, поддерживающим Responses API, структурированный вывод и встроенные инструменты примера. Также требуется платный ресурс **Grounding with Bing Search** , подключённый к проекту. Для вошедшей в систему учётной записи необходима роль **Пользователь Foundry** в проекте и разрешение на использование подключения Bing. Попросите администратора проекта с ролью **Менеджер проекта Foundry** создать или изменить подключение. Инструкции по входу в Azure и настройке подключения см. в разделе [Настройка курса](../../../00-course-setup/README.md) .

## 1\. Понимание мультиагентных систем

ИИ-агент — это система, возможности которой шире, чем у обычной большой языковой модели (БЯМ). Он может воспринимать окружающую среду, принимать решения и выполнять действия для достижения определённых целей. Мультиагентная система включает несколько таких агентов, которые совместно решают задачу, с которой одному агенту было бы трудно или невозможно справиться.

### Распространённые сценарии использования

  * **Решение сложных задач**: Разбиение большой задачи (например, планирование корпоративного мероприятия) на небольшие подзадачи, поручаемые специализированным агентам (например, агенту по бюджету, агенту по логистике и агенту по маркетингу).
  * **Виртуальные помощники**: Основной агент-помощник делегирует такие задачи, как планирование расписания, поиск информации и бронирование, другим специализированным агентам.
  * **Автоматизированное создание контента**: Рабочий процесс, в котором один агент создаёт черновик, другой проверяет его точность и стиль, а третий публикует.

### Шаблоны мультиагентных систем

Мультиагентные системы можно организовать по нескольким шаблонам, которые определяют взаимодействие между агентами:

  * **Последовательный**: Агенты работают в заранее заданном порядке, как на сборочной линии. Выход одного агента становится входом для следующего.
  * **Параллельный**: Агенты параллельно работают над разными частями задачи, а их результаты объединяются в конце.
  * **Условный**: Рабочий процесс выбирает разные пути в зависимости от результата работы агента, подобно конструкции if-then-else.

## 2\. Архитектура Workflow в Microsoft Agent Framework

Система рабочих процессов Agent Framework — это усовершенствованный механизм оркестрации, предназначенный для управления сложным взаимодействием нескольких агентов. Она построена на архитектуре, основанной на графах, и использует [модель выполнения в стиле Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), в которой обработка выполняется синхронизированными шагами, называемыми «супершагами».

### Основные компоненты

Архитектура состоит из трёх основных частей:

1.  **Исполнители**: Это базовые единицы обработки. В наших примерах `Agent` — это разновидность исполнителя. У каждого исполнителя может быть несколько обработчиков сообщений, которые автоматически вызываются в зависимости от типа полученного сообщения.
2.  **Рёбра**: Они задают путь, по которому сообщения передаются между исполнителями. Для рёбер можно задать условия, позволяющие динамически маршрутизировать данные по графу рабочего процесса.
3.  **Рабочий процесс**: Этот компонент оркестрирует весь процесс, управляя исполнителями, рёбрами и общим потоком выполнения. Он обеспечивает обработку сообщений в правильном порядке и передаёт события в поток для наблюдения за выполнением.

*Диаграмма основных компонентов системы рабочих процессов.*

Эта структура позволяет создавать надёжные и масштабируемые приложения, используя базовые шаблоны, такие как последовательные цепочки, разветвление/и объединение для параллельной обработки, а также логику switch-case для условных потоков.

## 3\. Практические примеры и анализ кода

Теперь рассмотрим, как с помощью этого фреймворка реализовать различные шаблоны рабочих процессов. Для каждого примера мы изучим код на Python и .NET.

### Пример 1. Простой последовательный рабочий процесс

Это самый простой шаблон: результат работы одного агента напрямую передаётся другому. В нашем сценарии участвуют гостиничный `FrontDesk` агент, который предлагает вариант путешествия, и `Concierge` агент, который затем проверяет эту рекомендацию.

*Диаграмма простого рабочего процесса FrontDesk —\> Concierge.*

#### Описание сценария

Путешественник просит порекомендовать, что посмотреть в Париже.

1.  Агент `FrontDesk` который должен отвечать кратко, предлагает посетить музей Лувр.
2.  Агент `Concierge` который отдаёт предпочтение аутентичным впечатлениям, получает это предложение. Он проверяет рекомендацию и предлагает более местный вариант, менее популярный среди туристов.

#### Анализ реализации на Python

В примере на Python сначала определяются и создаются два агента, каждому из которых назначены конкретные инструкции.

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

Затем для построения графа используется `WorkflowBuilder` . `front_desk_agent` задаётся как начальная точка, а ребро связывает его выход с `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Затем запускается рабочий процесс с исходным запросом пользователя.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Анализ реализации

Реализация на .NET построена по очень похожей логике. Сначала для имён и инструкций агентов задаются константы.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Агенты .NET используют общий клиент Responses с моделью из проекта Microsoft Foundry. `WorkflowBuilder` направляет рекомендацию стойки регистрации рецензенту.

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

Затем запускается рабочий процесс с сообщением пользователя, а результаты передаются в поток.

### Пример 2. Многоэтапный последовательный рабочий процесс

Этот шаблон расширяет простую последовательность, добавляя в неё несколько агентов. Он подходит для процессов, включающих несколько этапов доработки или преобразования.

#### Описание сценария

Пользователь отправляет изображение гостиной и просит составить смету на мебель.

1.  **Sales-Agent**: Определяет предметы мебели на изображении и составляет список.
2.  **Price-Agent**: Получает список предметов и составляет подробную разбивку цен, включая бюджетные, средние и премиальные варианты.
3.  **Quote-Agent**: Получает список с ценами и оформляет его в виде официальной сметы в Markdown.

*Диаграмма рабочего процесса Sales —\> Price —\> Quote.*

#### Анализ реализации на Python

Определяются три агента, каждый со своей специализированной ролью. Для построения цепочки рабочего процесса используется `add_edge` : `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Входные данные — это `ChatMessage` содержащий текст и URI изображения. Фреймворк передаёт результат каждого агента следующему по цепочке, пока не будет сформирована итоговая смета.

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

#### .NET (C\#) Анализ реализации

Пример на .NET повторяет версию на Python. Создаются три агента (`salesAgent`, `priceAgent`, `quoteAgent`) . Компонент `WorkflowBuilder` связывает их в последовательную цепочку.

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

Сообщение пользователя формируется из данных изображения (в виде байтов) и текстового запроса. Метод `InProcessExecution.RunStreamingAsync` запускает рабочий процесс, а итоговый результат извлекается из потока.

### Пример 3. Параллельный рабочий процесс

Этот шаблон применяется, когда задачи можно выполнять одновременно, чтобы сэкономить время. Он включает разветвление на нескольких агентов и последующее объединение результатов.

#### Описание сценария

Пользователь просит спланировать поездку в Сиэтл.

1.  **Диспетчер (Разветвление)**: Запрос пользователя одновременно отправляется двум агентам.
2.  **Агент-исследователь**: Изучает достопримечательности, погоду и важные аспекты поездки в Сиэтл в декабре.
3.  **Агент-планировщик**: Самостоятельно составляет подробный маршрут поездки по дням.
4.  **Агрегатор (Объединение)**: Результаты работы исследователя и планировщика собираются и вместе представляются как итоговый результат.

*Диаграмма параллельного рабочего процесса с исследователем и планировщиком.*

#### Анализ реализации на Python

В ноутбуке используется `InputDispatcher` исполнитель, чтобы отправить один и тот же запрос обоим агентам. `WorkflowBuilder` затем разветвляет это сообщение и назначает обоих агентов исполнителями выходных данных:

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

Оба агента независимо получают исходный запрос. Планировщик составляет маршрут на основе этого запроса; в таком графе он не может использовать ответ исследователя. Передавайте в поток события вывода рабочего процесса, чтобы пометить каждый ответ в соответствии с его `event.executor_id`; порядок завершения может различаться, поэтому не связывайте значение ответа с его позицией.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Если планировщику нужно использовать результаты исследователя, вместо разветвления используйте последовательное ребро:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

В последовательном графе выход исследователя передаётся планировщику до запуска последнего. Пример этого шаблона см. в разделе [Пример последовательного рабочего процесса](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) Анализ реализации

В .NET этот шаблон требует более явного определения. Создаются пользовательские исполнители (`ConcurrentStartExecutor` и `ConcurrentAggregationExecutor`) для обработки логики разветвления и объединения.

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

Затем компонент `WorkflowBuilder` использует `AddFanOutEdge` и `AddFanInBarrierEdge` для построения графа с этими пользовательскими исполнителями и агентами.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Пример 4. Условный рабочий процесс

В условных рабочих процессах используется логика ветвления, позволяющая системе выбирать разные пути на основании промежуточных результатов.

#### Описание сценария

Этот рабочий процесс автоматизирует создание и публикацию технического руководства.

1.  **Агент-евангелист**: Пишет черновик руководства на основе предоставленного плана и URL-адресов.
2.  **ContentReviewer-Agent**: Проверяет черновик и определяет, превышает ли количество слов 200.
3.  **Условное ветвление**:
      * **Если одобрено (`Yes`)**: Рабочий процесс переходит к `Publisher-Agent`.
      * **Если отклонено (`No`)**: Рабочий процесс останавливается и выводит причину отклонения.
4.  **Агент-публикатор**: Если черновик одобрен, этот агент сохраняет его в файл Markdown.

#### Анализ реализации на Python

В этом примере для реализации условной логики используется пользовательская функция `select_targets`. Эта функция передаётся в `add_multi_selection_edge_group` и направляет рабочий процесс в зависимости от `review_result` поля в ответе рецензента.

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

Для разбора JSON-вывода агентов и преобразования его в строго типизированные объекты, которые может проверять функция выбора, используются такие пользовательские исполнители, как `to_reviewer_result` .

#### .NET (C\#) Анализ реализации

В .NET автор черновика использует подключение Grounding with Bing Search проекта. Структурированный ответ рецензента преобразуется в `ReviewResult`; типизированные условия рёбер выбирают публикатор Code Interpreter или уведомление о необходимости доработки.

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

Только значение `Yes` передаётся в `publishExecutor`; `No` , который отправляет причину и черновик на доработку. Исполнитель проверки отклоняет любое другое значение.

## Заключение

Microsoft Agent Framework Workflow предоставляет надёжную и гибкую основу для оркестрации сложных мультиагентных систем. Используя архитектуру на основе графов и её основные компоненты, разработчики могут проектировать и создавать сложные рабочие процессы как на Python, так и на .NET. Для простых последовательных операций, параллельного выполнения или динамической условной логики фреймворк предлагает инструменты для создания мощных, масштабируемых и безопасных с точки зрения типов решений на базе ИИ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->