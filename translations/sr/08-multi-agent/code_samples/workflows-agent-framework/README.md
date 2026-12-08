# Израда апликација са више агената помоћу Microsoft Agent Framework Workflow-а

Овај водич ће вам помоћи да разумете и направите апликације са више агената користећи Microsoft Agent Framework. Истражићемо основне концепте система са више агената, детаљно ћемо размотрити архитектуру компоненте Workflow овог оквира и проћи кроз практичне примере у Python-у и .NET-у за различите обрасце токова рада.

### Предуслови за Microsoft Foundry за условни ток рада

Условни ток рада из лекције 8 захтева Foundry пројекат са применом која подржава Responses API, структурирани излаз и уграђене алатке узорка. Такође захтева плаћени ресурс **Grounding with Bing Search** повезан са пројектом. Пријављени идентитет мора да има улогу **Foundry User** у пројекту и дозволу за коришћење Bing везе. Замолите администратора пројекта са улогом **Foundry Project Manager** да креира или измени везу. Пратите упутства у одељку [Подешавање курса](../../../00-course-setup/README.md) за пријављивање у Azure и подешавање везе.

## 1\. Разумевање система са више агената

Агент вештачке интелигенције је систем који превазилази могућности стандардног великог језичког модела (LLM). Може да опажа своје окружење, доноси одлуке и предузима радње да би остварио одређене циљеве. Систем са више агената обухвата неколико оваквих агената који сарађују на решавању проблема који би један агент тешко или никако могао самостално да реши.

### Уобичајени сценарији примене

  * **Решавање сложених проблема**: Подела великог задатка (нпр. планирање догађаја на нивоу целе компаније) на мање подзадатке које обављају специјализовани агенти (нпр. агент за буџет, агент за логистику, агент за маркетинг).
  * **Виртуелни помоћници**: Главни агент помоћник делегира задатке као што су заказивање, истраживање и резервације другим специјализованим агентима.
  * **Аутоматизовано креирање садржаја**: Ток рада у ком један агент саставља садржај, други проверава његову тачност и тон, а трећи га објављује.

### Обрасци система са више агената

Системи са више агената могу да се организују у неколико образаца који одређују начин њихове интеракције:

  * **Секвенцијални**: Агенти раде у унапред одређеном редоследу, попут производне траке. Излаз једног агента постаје улаз следећег.
  * **Истовремени**: Агенти паралелно раде на различитим деловима задатка, а њихови резултати се обједињују на крају.
  * **Условни**: Ток рада прати различите путање у зависности од излаза агента, слично наредби if-then-else.

## 2\. Архитектура система Workflow у Microsoft Agent Framework-у

Систем Workflow оквира Agent Framework је напредни механизам за оркестрацију, осмишљен за управљање сложеним интеракцијама између више агената. Заснован је на архитектури графа која користи [модел извршавања у стилу Pregel-а](https://kowshik.github.io/JPregel/pregel_paper.pdf), у којем се обрада одвија у синхронизованим корацима који се називају „суперкораци“.

### Основне компоненте

Архитектуру чине три главна дела:

1.  **Извршиоци**: Они су основне јединице за обраду. У нашим примерима, `Agent` је врста извршиоца. Сваки извршилац може да има више обрађивача порука који се аутоматски позивају у зависности од врсте примљене поруке.
2.  **Ивице**: Оне одређују путању којом поруке пролазе између извршилаца. Ивице могу да имају услове, што омогућава динамичко усмеравање информација кроз граф тока рада.
3.  **Ток рада**: Ова компонента оркестрира цео процес, управља извршиоцима, ивицама и укупним током извршавања. Она обезбеђује да се поруке обрађују правилним редоследом и емитује догађаје ради праћења.

*Дијаграм који приказује основне компоненте система тока рада.*

Ова структура омогућава израду поузданих и скалабилних апликација помоћу основних образаца као што су секвенцијални ланци, разгранавање и обједињавање за паралелну обраду и логика switch-case за условне токове.

## 3\. Практични примери и анализа кода

Сада ћемо истражити како да применимо различите обрасце токова рада помоћу овог оквира. За сваки пример погледаћемо код у Python-у и .NET-у.

### Случај 1: Основни секвенцијални ток рада

Ово је најједноставнији образац, у ком се излаз једног агента директно прослеђује другом. Наш сценарио обухвата хотелског агента `FrontDesk` који даје препоруку за путовање, након чега је проверава агент `Concierge`.

*Дијаграм основног тока рада FrontDesk -\> Concierge.*

#### Позадина сценарија

Путник тражи препоруку за Париз.

1.  Агент `FrontDesk`, осмишљен да даје сажете одговоре, предлаже посету музеју Лувр.
2.  Агент `Concierge`, коме су аутентична искуства приоритет, прима овај предлог. Он проверава препоруку и даје повратне информације, предлажући локалнију алтернативу коју посећује мање туриста.

#### Анализа имплементације у Python-у

У примеру за Python прво дефинишемо и креирамо два агента, сваки са посебним упутствима.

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

Затим се `WorkflowBuilder` користи за изградњу графа. `front_desk_agent` је постављен као почетна тачка, а креира се ивица која повезује његов излаз са `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

#### Анализа имплементације у .NET-у (C\#)

Имплементација у .NET-у прати веома сличну логику. Најпре се дефинишу константе за имена и упутства агената.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET агенти деле клијент за Responses који користи модел из Microsoft Foundry пројекта. `WorkflowBuilder` усмерава препоруку рецепције ка рецензенту.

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

Затим се ток рада покреће са корисничком поруком, а резултати се емитују као ток.

### Случај 2: Вишекорачни секвенцијални ток рада

Овај образац проширује основни низ тако што укључује више агената. Идеалан је за процесе који захтевају више фаза дораде или трансформације.

#### Позадина сценарија

Корисник доставља слику дневне собе и тражи предрачун за намештај.

1.  **Агент продаје**: Препознаје комаде намештаја на слици и прави списак.
2.  **Агент за цене**: Преузима списак предмета и даје детаљан преглед цена, укључујући повољне, средње и премијум опције.
3.  **Агент за предрачун**: Преузима списак са ценама и обликује га у званични документ са предрачуном у формату Markdown.

*Дијаграм тока рада Продаја -\> Цена -\> Предрачун.*

#### Анализа имплементације у Python-у

Дефинисана су три агента, сваки са специјализованом улогом. Ток рада се гради помоћу `add_edge` да би се направио ланац: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Улаз је `ChatMessage` који садржи и текст и URI слике. Оквир прослеђује излаз сваког агента следећем у низу све док се не генерише коначни предрачун.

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

#### Анализа имплементације у .NET-у (C\#)

Пример за .NET опонаша верзију за Python. Креирају се три агента (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` их повезује секвенцијално.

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

Корисничка порука се саставља од података слике (у облику бајтова) и текстуалног упита. Метод `InProcessExecution.RunStreamingAsync` покреће ток рада, а коначни излаз се преузима из тока.

### Случај 3: Истовремени ток рада

Овај образац се користи када задаци могу да се обављају истовремено ради уштеде времена. Обухвата „разгранавање“ ка више агената и „обједињавање“ ради спајања резултата.

#### Позадина сценарија

Корисник тражи да се испланира путовање у Сијетл.

1.  **Диспечер (разгранавање)**: Кориснички захтев се истовремено шаље двама агентима.
2.  **Агент истраживач**: Истражује атракције, временске прилике и важне ставке које треба узети у обзир за путовање у Сијетл у децембру.
3.  **Агент за план**: Самостално прави детаљан план путовања по данима.
4.  **Обједињивач (обједињавање)**: Излази агента истраживача и агента за план се прикупљају и представљају заједно као коначни резултат.

*Дијаграм истовременог тока рада истраживача и планера.*

#### Анализа имплементације у Python-у

Бележница користи извршиоца `InputDispatcher` да пошаље исти захтев оба агента. `WorkflowBuilder` затим прослеђује ту поруку обема гранама и одређује оба агента као извршиоце излаза:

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

Оба агента независно примају изворни захтев. Планер прави план путовања на основу тог захтева; у овом графу не може да користи одговор истраживача. Емитујте догађаје излаза тока рада и означите сваки одговор његовим `event.executor_id`; редослед завршетка може да варира, зато не приписујте значење положају одговора.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ако планер мора да користи налазе истраживача, уместо разгранавања користите секвенцијалну ивицу:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Секвенцијални граф прослеђује излаз истраживача планеру пре него што се планер покрене. Образац је приказан у [примеру секвенцијалног тока рада](#case-2-multi-step-sequential-workflow).

#### Анализа имплементације у .NET-у (C\#)

У .NET-у овај образац захтева изричитију дефиницију. Креирају се прилагођени извршиоци (`ConcurrentStartExecutor` и `ConcurrentAggregationExecutor`) за обраду логике разгранавања и обједињавања.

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

`WorkflowBuilder` затим користи `AddFanOutEdge` и `AddFanInBarrierEdge` да изгради граф са овим прилагођеним извршиоцима и агентима.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Случај 4: Условни ток рада

Условни токови рада уводе логику гранања, што систему омогућава да прати различите путање у зависности од међурезултата.

#### Позадина сценарија

Овај ток рада аутоматизује креирање и објављивање техничког упутства.

1.  **Агент еванђелиста**: Пише нацрт упутства на основу задатог плана и URL-ова.
2.  **Агент за преглед садржаја**: Прегледа нацрт. Проверава да ли број речи премашује 200.
3.  **Условна грана**:
      * **Ако је одобрено (`Yes`)**: Ток рада наставља се до `Publisher-Agent`.
      * **Ако је одбијено (`No`)**: Ток рада се зауставља и исписује разлог одбијања.
4.  **Агент за објављивање**: Ако је нацрт одобрен, овај агент чува садржај у датотеци Markdown.

#### Анализа имплементације у Python-у

Овај пример користи прилагођену функцију, `select_targets`, за примену условне логике. Ова функција се прослеђује у `add_multi_selection_edge_group` и усмерава ток рада на основу поља `review_result` у излазу рецензента.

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

Прилагођени извршиоци као што је `to_reviewer_result` користе се за рашчлањивање JSON излаза агената и претварање у објекте са строгим типовима које функција за избор може да провери.

#### Анализа имплементације у .NET-у (C\#)

У .NET-у, аутор нацрта користи везу пројекта Grounding with Bing Search. Структурирани одговор рецензента постаје `ReviewResult`; услови типизованих ивица бирају издавача који користи Code Interpreter или обавештење о потреби за ревизијом.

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

Само `Yes` стиже до `publishExecutor`; `No` шаље разлог и нацрт назад на ревизију. Извршилац прегледа одбија сваку другу вредност.

## Закључак

Microsoft Agent Framework Workflow пружа поуздану и флексибилну основу за оркестрацију сложених система са више агената. Користећи његову архитектуру засновану на графовима и основне компоненте, програмери могу да осмисле и имплементирају софистициране токове рада и у Python-у и у .NET-у. Без обзира на то да ли ваша апликација захтева једноставну секвенцијалну обраду, паралелно извршавање или динамичку условну логику, овај оквир нуди алатке за изградњу моћних, скалабилних решења заснованих на вештачкој интелигенцији са безбедношћу типова.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->