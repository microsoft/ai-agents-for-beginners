# Создание мультиагентных приложений с помощью Microsoft Agent Framework Workflow

Это руководство поможет вам разобраться в создании мультиагентных приложений с помощью Microsoft Agent Framework. Мы рассмотрим основные понятия мультиагентных систем, изучим архитектуру компонента Workflow и разберём практические примеры различных шаблонов рабочих процессов на Python и .NET.

### Предварительные требования Microsoft Foundry для условного рабочего процесса

Для условного рабочего процесса из урока 8 требуется проект Foundry с развёртыванием, поддерживающим Responses API, структурированный вывод и встроенные инструменты примера. Также необходим платный ресурс **Grounding with Bing Search** подключённый к проекту. Вошедшей в систему учётной записи необходимо назначить роль **Foundry User** в проекте и предоставить разрешение на использование подключения Bing. Обратитесь к администратору проекта с ролью **Foundry Project Manager** для создания или изменения подключения. Следуйте инструкциям в разделе [Настройка курса](../../../00-course-setup/README.md) для входа в Azure и настройки подключения.

## 1\. Понимание мультиагентных систем

ИИ-агент — это система, возможности которой превосходят возможности стандартной большой языковой модели (LLM). Он может воспринимать окружающую среду, принимать решения и действовать для достижения конкретных целей. Мультиагентная система состоит из нескольких таких агентов, совместно решающих задачу, с которой одному агенту было бы трудно или невозможно справиться.

### Типичные сценарии применения

  * **Решение сложных задач**: Разбиение крупной задачи (например, планирование корпоративного мероприятия) на более мелкие подзадачи, выполняемые специализированными агентами (например, агентом по бюджету, агентом по логистике и агентом по маркетингу).
  * **Виртуальные помощники**: Основной агент-помощник делегирует другим специализированным агентам такие задачи, как планирование расписания, поиск информации и бронирование.
  * **Автоматизированное создание контента**: Рабочий процесс, в котором один агент создаёт черновик, другой проверяет точность и стиль, а третий публикует материал.

### Шаблоны мультиагентных систем

Мультиагентные системы можно организовать по нескольким шаблонам, определяющим взаимодействие между агентами:

  * **Последовательный**: Агенты работают в заранее определённом порядке, как на сборочной линии. Результат работы одного агента становится входными данными для следующего.
  * **Параллельный**: Агенты параллельно работают над разными частями задачи, а в конце их результаты объединяются.
  * **Условный**: Рабочий процесс выбирает разные пути в зависимости от результата работы агента, подобно конструкции if-then-else.

## 2\. Архитектура Workflow в Microsoft Agent Framework

Система рабочих процессов Agent Framework — это усовершенствованный механизм оркестрации, предназначенный для управления сложным взаимодействием между несколькими агентами. Она построена на архитектуре на основе графов и использует [модель выполнения в стиле Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), в которой обработка происходит синхронизированными шагами, называемыми «супершагами».

### Основные компоненты

Архитектура состоит из трёх основных частей:

1.  **Исполнители**: Это базовые единицы обработки. В наших примерах `Agent` — это тип исполнителя. У каждого исполнителя может быть несколько обработчиков сообщений, которые автоматически вызываются в зависимости от типа полученного сообщения.
2.  **Рёбра**: Они задают путь, по которому сообщения перемещаются между исполнителями. Для рёбер можно задать условия, обеспечивающие динамическую маршрутизацию данных в графе рабочего процесса.
3.  **Рабочий процесс**: Этот компонент оркеструет весь процесс, управляя исполнителями, рёбрами и общим ходом выполнения. Он обеспечивает обработку сообщений в правильном порядке и передаёт поток событий для наблюдения за выполнением.

*Диаграмма основных компонентов системы рабочих процессов.*

Такая структура позволяет создавать надёжные и масштабируемые приложения, используя базовые шаблоны, например последовательные цепочки, разветвление/и объединение параллельной обработки, а также логику switch-case для условных переходов.

## 3\. Практические примеры и разбор кода

Теперь рассмотрим реализацию различных шаблонов рабочих процессов с помощью этой платформы. Для каждого примера мы изучим код на Python и .NET.

### Случай 1: простой последовательный рабочий процесс

Это простейший шаблон: результат работы одного агента напрямую передаётся другому. В нашем сценарии гостиничный `FrontDesk` агент даёт рекомендацию для путешествия, которую затем проверяет агент `Concierge` .

*Диаграмма базового рабочего процесса «Стойка регистрации —\> консьерж».*

#### Описание сценария

Путешественник просит порекомендовать место в Париже.

1.  Агент `FrontDesk` разработан для краткости и предлагает посетить музей Лувр.
2.  Агент `Concierge` получает эту рекомендацию и проверяет её, отдавая предпочтение аутентичным впечатлениям. Он предлагает более местный вариант, менее популярный среди туристов.

#### Разбор реализации на Python

В примере на Python мы сначала определяем и создаём двух агентов, задавая каждому отдельные инструкции.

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

Затем для построения графа используется `WorkflowBuilder` . Компонент `front_desk_agent` запускает рабочий процесс и передаёт ему ответ. Ответ агента-рецензента становится результатом рабочего процесса `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Наконец, рабочий процесс выполняется с исходным запросом пользователя.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Разбор реализации

Реализация на .NET построена по очень похожей логике. Сначала задаются константы для имён агентов и инструкций.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Агенты .NET используют общий клиент Responses с моделью из проекта Microsoft Foundry. `WorkflowBuilder` направляет рекомендацию сотрудника стойки регистрации рецензенту.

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

Затем рабочий процесс запускается с сообщением пользователя, а результаты передаются потоком.

### Случай 2: многоэтапный последовательный рабочий процесс

Этот шаблон расширяет базовую последовательность, добавляя новых агентов. Он идеально подходит для процессов, требующих нескольких этапов доработки или преобразования.

#### Описание сценария

Пользователь просит рассчитать стоимость мебели на основе описания или изображения гостиной.

1.  **Агент по продажам**: Определяет предметы мебели и составляет список.
2.  **Агент по ценообразованию**: Принимает список предметов и составляет подробную разбивку цен, включая бюджетные, средние и премиальные варианты.
3.  **Агент по подготовке предложения**: Получает список с ценами и оформляет его в виде официального документа с предложением в Markdown.

*Диаграмма рабочего процесса «Продажи —\> цены —\> предложение».*

#### Разбор реализации на Python

Определяются три агента, каждый со своей специализированной ролью. Рабочий процесс строится с помощью `add_edge` для создания цепочки: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Входные данные — текстовое описание комнаты. Каждый агент передаёт свой ответ следующему. Ответ агента по подготовке предложения становится результатом рабочего процесса.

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

#### .NET (C\#) Разбор реализации

Пример на .NET повторяет версию на Python. Создаются три агента (`salesAgent`, `priceAgent`, `quoteAgent`) . Компонент `WorkflowBuilder` соединяет их в последовательную цепочку.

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

Сообщение пользователя формируется с данными изображения (в виде байтов) и текстовым запросом. Метод `InProcessExecution.RunStreamingAsync` запускает рабочий процесс, а окончательный результат извлекается из потока.

### Случай 3: параллельный рабочий процесс

Этот шаблон используется, когда задачи можно выполнять одновременно, чтобы сэкономить время. Он включает «разветвление» на несколько агентов и «объединение» для сведения результатов.

#### Описание сценария

Пользователь просит спланировать поездку в Сиэтл.

1.  **Диспетчер (Разветвление)**: Запрос пользователя одновременно отправляется двум агентам.
2.  **Агент-исследователь**: Изучает достопримечательности, погоду и важные аспекты поездки в Сиэтл в декабре.
3.  **Агент-планировщик**: Самостоятельно составляет подробный маршрут поездки по дням.
4.  **Агрегатор (Объединение)**: Результаты работы исследователя и планировщика собираются и представляются вместе в качестве итогового ответа.

*Диаграмма параллельного рабочего процесса исследователя и планировщика.*

#### Разбор реализации на Python

В записной книжке используется `InputDispatcher` исполнитель для отправки одного и того же запроса обоим агентам. `WorkflowBuilder` затем рассылает это сообщение и назначает обоих агентов исполнителями выходных данных:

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

Оба агента независимо получают исходный запрос. Планировщик составляет маршрут на его основе и не может использовать ответ исследователя в этом графе. Передавайте поток событий вывода рабочего процесса, чтобы указывать, какой агент сформировал каждый ответ `event.executor_id`; порядок завершения может различаться, поэтому не следует определять смысл ответа по его позиции.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Если планировщику нужно использовать результаты исследователя, используйте последовательное ребро вместо разветвления:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

В последовательном графе результат работы исследователя передаётся планировщику до его запуска. См. пример [последовательного рабочего процесса](#case-2-multi-step-sequential-workflow) для ознакомления с этим шаблоном.

#### .NET (C\#) Разбор реализации

В .NET для этого шаблона требуется более явно задать структуру. Создаются пользовательские исполнители (`ConcurrentStartExecutor` и `ConcurrentAggregationExecutor`) для обработки логики разветвления и объединения.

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

Затем `WorkflowBuilder` использует `AddFanOutEdge` и `AddFanInBarrierEdge` для построения графа с этими пользовательскими исполнителями и агентами.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Случай 4: условный рабочий процесс

Условные рабочие процессы добавляют логику ветвления, позволяя системе выбирать разные пути в зависимости от промежуточных результатов.

#### Описание сценария

Этот рабочий процесс автоматизирует создание и публикацию технического руководства.

1.  **Агент-евангелист**: Пишет черновик руководства на основе заданного плана и URL-адресов.
2.  **Агент-рецензент контента**: Проверяет черновик и выясняет, превышает ли количество слов 200.
3.  **Условное ветвление**:
      * **Если одобрено (`Yes`)**: Рабочий процесс продолжается к `Publisher-Agent`.
      * **Если отклонено (`No`)**: Рабочий процесс останавливается и выводит причину отклонения.
4.  **Агент-публикатор**: Если черновик одобрен, этот агент сохраняет содержимое в файл Markdown.

#### Разбор реализации на Python

В этом примере используется пользовательская функция `select_targets`для реализации условной логики. Эта функция передаётся в `add_multi_selection_edge_group` и направляет рабочий процесс на основе поля `review_result` из результата рецензента.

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

Для анализа вывода агентов в формате JSON и преобразования его в строго типизированные объекты, которые может проверять функция выбора, используются пользовательские исполнители, например `to_reviewer_result` .

#### .NET (C\#) Разбор реализации

В .NET агент-составитель использует подключение Grounding with Bing Search проекта. Структурированный ответ рецензента становится `ReviewResult`; типизированные условия рёбер выбирают публикатор Code Interpreter или уведомление о необходимости доработки.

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

Только `Yes` переходит к `publishExecutor`; `No` отправляет причину и черновик на доработку. Исполнитель проверки отклоняет любое другое значение.

## Заключение

Microsoft Agent Framework Workflow предоставляет надёжную и гибкую основу для оркестрации сложных мультиагентных систем. Используя архитектуру на основе графов и её основные компоненты, разработчики могут проектировать и реализовывать сложные рабочие процессы на Python и .NET. Независимо от того, требуется ли вашему приложению простая последовательная обработка, параллельное выполнение или динамическая условная логика, платформа предлагает инструменты для создания мощных, масштабируемых и безопасных по типам решений на основе ИИ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->