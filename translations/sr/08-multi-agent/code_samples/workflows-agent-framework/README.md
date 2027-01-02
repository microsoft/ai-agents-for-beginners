# Израда вишесистемских апликација помоћу Microsoft Agent Framework Workflow

Овај водич ће вас провести кроз разумевање и израду вишесистемских апликација помоћу Microsoft Agent Framework-а. Истражићемо основне концепте вишесистемских система, детаљније ћемо размотрити архитектуру компоненте Workflow и проћи кроз практичне примере у Python-у и .NET-у за различите обрасце токова рада.

### Предуслови за Microsoft Foundry за условни ток рада

Условни ток рада из лекције 8 захтева Foundry пројекат са применом која подржава Responses API, структурирани излаз и уграђене алатке овог примера. Такође захтева плаћени ресурс **Grounding with Bing Search** повезан са пројектом. Пријављени идентитет мора да има улогу **Foundry User** у пројекту и дозволу за коришћење Bing везе. Затражите од администратора пројекта који има улогу **Foundry Project Manager** да креира или измени везу. Пратите упутства у одељку [Подешавање курса](../../../00-course-setup/README.md) за пријављивање у Azure и подешавање везе.

## 1\. Разумевање вишесистемских система

AI агент је систем чије могућности превазилазе могућности стандардног великог језичког модела (LLM). Може да опажа своје окружење, доноси одлуке и предузима радње ради постизања одређених циљева. Вишесистемски систем чини више таквих агената који сарађују на решавању проблема са којим би један агент тешко или никако могао сам да се избори.

### Уобичајени сценарији примене

  * **Решавање сложених проблема**: Разлагање великог задатка (нпр. планирања догађаја за целу компанију) на мање подзадатке које обављају специјализовани агенти (нпр. агент за буџет, логистику и маркетинг).
  * **Виртуелни асистенти**: Главни асистент делегира задатке попут заказивања, истраживања и резервација другим специјализованим агентима.
  * **Аутоматизовано креирање садржаја**: Ток рада у ком један агент саставља садржај, други проверава његову тачност и тон, а трећи га објављује.

### Обрасци вишесистемских система

Вишесистемски системи могу бити организовани према неколико образаца који одређују начин њихове интеракције:

  * **Секвенцијални**: Агенти раде у унапред одређеном редоследу, попут покретне траке. Излаз једног агента постаје улаз следећег.
  * **Истовремени**: Агенти паралелно раде на различитим деловима задатка, а њихови резултати се обједињују на крају.
  * **Условни**: Ток рада прати различите путање у зависности од излаза агента, слично наредби if-then-else.

## 2\. Архитектура тока рада Microsoft Agent Framework-а

Систем токова рада Agent Framework-а је напредни механизам за оркестрацију, осмишљен за управљање сложеним интеракцијама између више агената. Заснован је на архитектури графа која користи [модел извршавања у стилу Pregel-а](https://kowshik.github.io/JPregel/pregel_paper.pdf), у којем се обрада одвија у синхронизованим корацима који се називају „суперкораци“.

### Основне компоненте

Архитектуру чине три главна дела:

1.  **Извршиоци**: Ово су основне јединице за обраду. У нашим примерима, један `Agent` је тип извршиоца. Сваки извршилац може да има више обрађивача порука који се аутоматски позивају на основу типа примљене поруке.
2.  **Гране**: Оне одређују путању којом поруке пролазе између извршилаца. Гране могу имати услове, што омогућава динамичко усмеравање информација кроз граф тока рада.
3.  **Ток рада**: Ова компонента оркестрира цео процес, управља извршиоцима и гранама и одређује целокупан ток извршавања. Обезбеђује да се поруке обрађују исправним редоследом и емитује догађаје ради надгледања.

*Дијаграм који приказује основне компоненте система токова рада.*

Ова структура омогућава изградњу поузданих и скалабилних апликација помоћу основних образаца као што су секвенцијални ланци, раздвајање тока/и његово поновно спајање за паралелну обраду и логика switch-case за условне токове.

## 3\. Практични примери и анализа кода

Сада ћемо истражити како помоћу оквира применити различите обрасце токова рада. За сваки пример размотрићемо код у Python-у и .NET-у.

### Пример 1: Основни секвенцијални ток рада

Ово је најједноставнији образац, у ком се излаз једног агента директно прослеђује другом. У нашем сценарију, хотелски `FrontDesk` агент даје препоруку за путовање, коју затим прегледа `Concierge` агент.

*Дијаграм основног тока FrontDesk -\> Concierge.*

#### Позадина сценарија

Путник тражи препоруку за Париз.

1.  Агент `FrontDesk` осмишљен да буде кратак, предлаже посету музеју Лувр.
2.  Агент `Concierge` који даје предност аутентичним доживљајима, прима овај предлог. Прегледа препоруку и даје повратне информације, предлажући локалнију и мање туристичку алтернативу.

#### Анализа примене у Python-у

У примеру за Python најпре дефинишемо и креирамо два агента, сваки са посебним упутствима.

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

Затим се `WorkflowBuilder` користи за изградњу графа. Компонента `front_desk_agent` покреће ток рада и прослеђује му свој одговор. Одговор рецензента је излаз тока рада. `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

На крају се ток рада извршава са почетним корисничким упитом.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Анализа примене

.NET имплементација користи веома сличну логику. Најпре се дефинишу константе за имена и упутства агената.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET агенти деле клијент за Responses заснован на моделу из пројекта Microsoft Foundry. `WorkflowBuilder` усмерава препоруку рецепције рецензенту.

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

Затим се ток рада покреће корисничком поруком, а резултати се прослеђују у облику тока.

### Пример 2: Вишестепени секвенцијални ток рада

Овај образац проширује основни низ додавањем више агената. Идеалан је за процесе који захтевају више фаза дораде или трансформације.

#### Позадина сценарија

Корисник тражи понуду за намештај на основу описа или слике дневне собе.

1.  **Агент продаје**: Препознаје предмете намештаја и саставља списак.
2.  **Агент за цене**: Узима списак предмета и даје детаљан преглед цена, укључујући повољне, средње и премијум опције.
3.  **Агент за понуде**: Добија списак са ценама и обликује га у формални документ понуде у Markdown формату.

*Дијаграм тока рада Продаја -\> Цене -\> Понуда.*

#### Анализа примене у Python-у

Дефинисана су три агента, сваки са специјализованом улогом. Ток рада се гради помоћу `add_edge` да би се направио ланац: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Улаз је текстуални опис собе. Сваки агент прослеђује свој одговор следећем агенту. Одговор агента за понуде је излаз тока рада.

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

#### .NET (C\#) Анализа примене

.NET пример одражава верзију у Python-у. Креирају се три агента (`salesAgent`, `priceAgent`, `quoteAgent`) . Компонента `WorkflowBuilder` повезује их секвенцијално.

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

Корисничка порука се саставља од података слике (у облику бајтова) и текстуалног упита. Метода `InProcessExecution.RunStreamingAsync` покреће ток рада, а коначни излаз преузима се из тока.

### Пример 3: Истовремени ток рада

Овај образац се користи када се задаци могу обављати истовремено ради уштеде времена. Обухвата „раздвајање тока“ ка више агената и „поновно спајање тока“ ради обједињавања резултата.

#### Позадина сценарија

Корисник тражи да се испланира путовање у Сијетл.

1.  **Диспечер (Раздвајање тока)**: Кориснички захтев се истовремено шаље двама агентима.
2.  **Агент истраживач**: Истражује знаменитости, временске прилике и важне детаље за путовање у Сијетл у децембру.
3.  **Агент планер**: Самостално саставља детаљан план путовања по данима.
4.  **Обједињивач (Поновно спајање тока)**: Излази истраживача и планера прикупљају се и заједно представљају као коначни резултат.

*Дијаграм истовременог тока рада истраживача и планера.*

#### Анализа примене у Python-у

Бележница користи `InputDispatcher` извршиоца за слање истог захтева обема агентима. `WorkflowBuilder` затим шаље ту поруку обема путањама и одређује оба агента као извршиоце излаза:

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

Оба агента независно примају изворни захтев. Планер на основу њега прави план пута; у овом графу не може да користи одговор истраживача. Емитујте излазне догађаје тока рада да бисте уз сваки одговор навели његово `event.executor_id`; редослед завршетка може да се разликује, зато немојте закључивати значење на основу позиције одговора.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ако планер мора да користи налазе истраживача, уместо раздвајања тока употребите секвенцијалну грану:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Секвенцијални граф прослеђује излаз истраживача планеру пре него што се планер покрене. Погледајте [пример секвенцијалног тока рада](#case-2-multi-step-sequential-workflow) за овај образац.

#### .NET (C\#) Анализа примене

У .NET-у овај образац захтева изричитију дефиницију. Прилагођени извршиоци (`ConcurrentStartExecutor` и `ConcurrentAggregationExecutor`) креирају се за обраду логике раздвајања и поновног спајања тока.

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

Компонента `WorkflowBuilder` затим користи `AddFanOutEdge` и `AddFanInBarrierEdge` да би изградила граф са овим прилагођеним извршиоцима и агентима.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Пример 4: Условни ток рада

Условни токови рада уводе логику гранања и омогућавају систему да бира различите путање на основу међурезултата.

#### Позадина сценарија

Овај ток рада аутоматизује креирање и објављивање техничког водича.

1.  **Агент еванђелиста**: Пише нацрт водича на основу датог плана и URL адреса.
2.  **Агент рецензент садржаја**: Прегледа нацрт. Проверава да ли има више од 200 речи.
3.  **Условна грана**:
      * **Ако је одобрено (`Yes`)**: Ток рада наставља се до `Publisher-Agent`.
      * **Ако је одбијено (`No`)**: Ток рада се зауставља и приказује разлог одбијања.
4.  **Агент издавач**: Ако је нацрт одобрен, овај агент чува садржај у Markdown датотеци.

#### Анализа примене у Python-у

Овај пример користи прилагођену функцију `select_targets`за примену условне логике. Ова функција се прослеђује компоненти `add_multi_selection_edge_group` и усмерава ток рада на основу поља `review_result` из излаза рецензента.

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

Прилагођени извршиоци, попут `to_reviewer_result` користе се за анализу JSON излаза агената и његово претварање у објекте са јаким типовима које функција за избор може да провери.

#### .NET (C\#) Анализа примене

У .NET-у, аутор нацрта користи везу Grounding with Bing Search у пројекту. Структурирани одговор рецензента постаје `ReviewResult`; услови типизованих грана бирају издавача који користи Code Interpreter или обавештење о потреби за изменама.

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

Само `Yes` стиже до `publishExecutor`; `No` шаље разлог и нацрт назад на дораду. Извршилац за рецензију одбија све друге вредности.

## Закључак

Microsoft Agent Framework Workflow пружа поуздану и флексибилну основу за оркестрацију сложених вишесистемских система. Коришћењем његове архитектуре засноване на графовима и основних компоненти, програмери могу да осмисле и примене софистициране токове рада у Python-у и .NET-у. Било да вашој апликацији треба једноставна секвенцијална обрада, паралелно извршавање или динамичка условна логика, овај оквир нуди алатке за изградњу моћних, скалабилних решења заснованих на вештачкој интелигенцији са безбедношћу типова.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->