# Kuunda Programu za Mawakala Wengi kwa Microsoft Agent Framework Workflow

Mafunzo haya yatakuongoza kuelewa na kuunda programu za mawakala wengi kwa kutumia Microsoft Agent Framework. Tutachunguza dhana kuu za mifumo ya mawakala wengi, tuchambue usanifu wa kipengele cha Workflow cha mfumo huu, na kupitia mifano ya vitendo katika Python na .NET kwa miundo tofauti ya mtiririko wa kazi.

### Masharti ya Microsoft Foundry kwa mtiririko wa kazi wa masharti

Mtiririko wa kazi wa masharti wa Somo la 8 unahitaji mradi wa Foundry wenye uwekaji unaotumia Responses API, matokeo yenye muundo, na zana zilizojengewa ndani za mfano. Pia unahitaji **Grounding with Bing Search** inayolipiwa iliyounganishwa na mradi. Utambulisho ulioingia unahitaji ruhusa ya **Foundry User** kwenye mradi na ruhusa ya kutumia muunganisho wa Bing. Mwombe msimamizi wa mradi aliye na jukumu la **Foundry Project Manager** au zaidi aunde au abadili muunganisho huo. Fuata [Usanidi wa Kozi](../../../00-course-setup/README.md) kwa ajili ya kuingia kwenye Azure na usanidi wa muunganisho.

## 1\. Kuelewa Mifumo ya Mawakala Wengi

Wakala wa AI ni mfumo wenye uwezo unaozidi ule wa modeli ya kawaida kubwa ya lugha (LLM). Unaweza kutambua mazingira yake, kufanya maamuzi, na kuchukua hatua ili kufikia malengo mahususi. Mfumo wa mawakala wengi hujumuisha mawakala kadhaa wanaoshirikiana kutatua tatizo ambalo lingekuwa gumu au lisilowezekana kwa wakala mmoja kulitatua peke yake.

### Matukio ya Kawaida ya Matumizi

  * **Utatuzi wa Matatizo Changamano**: Kugawanya kazi kubwa (kwa mfano, kupanga tukio la kampuni nzima) katika majukumu madogo yanayoshughulikiwa na mawakala waliobobea (kwa mfano, wakala wa bajeti, wakala wa uratibu, na wakala wa masoko).
  * **Wasaidizi wa Mtandaoni**: Wakala mkuu msaidizi hukasimu majukumu kama kupanga ratiba, utafiti, na kuweka nafasi kwa mawakala wengine waliobobea.
  * **Uundaji wa Maudhui Kiotomatiki**: Mtiririko wa kazi ambapo wakala mmoja huandika rasimu ya maudhui, mwingine hukagua usahihi na mtindo wake, na wa tatu huyachapisha.

### Miundo ya Mawakala Wengi

Mifumo ya mawakala wengi inaweza kupangwa kwa miundo kadhaa, ambayo huamua namna wanavyotangamana:

  * **Mfuatano**: Mawakala hufanya kazi kwa mpangilio uliowekwa awali, kama kwenye mstari wa uzalishaji. Matokeo ya wakala mmoja huwa ingizo la anayefuata.
  * **Sambamba**: Mawakala hufanya kazi kwa wakati mmoja kwenye sehemu tofauti za kazi, na matokeo yao hukusanywa mwishoni.
  * **Yenye Masharti**: Mtiririko wa kazi hufuata njia tofauti kulingana na matokeo ya wakala, sawa na kauli ya if-then-else.

## 2\. Usanifu wa Microsoft Agent Framework Workflow

Mfumo wa mtiririko wa kazi wa Agent Framework ni injini ya hali ya juu ya uratibu iliyoundwa kudhibiti mwingiliano changamano kati ya mawakala wengi. Umejengwa kwa usanifu unaotegemea grafu unaotumia [muundo wa utekelezaji wa mtindo wa Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), ambapo uchakataji hufanyika katika hatua zilizosawazishwa zinazoitwa "supersteps."

### Vipengele Vikuu

Usanifu huu una sehemu kuu tatu:

1.  **Vitekelezaji**: Hivi ndivyo vitengo vya msingi vya uchakataji. Katika mifano yetu, `Agent` ni aina ya kitekelezaji. Kila kitekelezaji kinaweza kuwa na vidhibiti vingi vya ujumbe vinavyoitwa kiotomatiki kulingana na aina ya ujumbe uliopokelewa.
2.  **Viunganishi**: Hivi hufafanua njia ambazo ujumbe hupitia kati ya vitekelezaji. Viunganishi vinaweza kuwa na masharti, hivyo kuruhusu uelekezaji wa taarifa kupitia grafu ya mtiririko wa kazi kulingana na hali.
3.  **Mtiririko wa Kazi**: Kipengele hiki huratibu mchakato mzima, kikidhibiti vitekelezaji, viunganishi, na mtiririko wa jumla wa utekelezaji. Huhakikisha kuwa ujumbe unachakatwa kwa mpangilio sahihi na hutiririsha matukio kwa ajili ya ufuatiliaji.

*Mchoro unaoonyesha vipengele vikuu vya mfumo wa mtiririko wa kazi.*

Muundo huu huwezesha kuunda programu imara na zinazoweza kupanuliwa kwa kutumia miundo ya msingi kama minyororo ya mfuatano, fan-out/fan-in kwa uchakataji sambamba, na mantiki ya switch-case kwa mtiririko wenye masharti.

## 3\. Mifano ya Vitendo na Uchambuzi wa Msimbo

Sasa, tuchunguze jinsi ya kutekeleza miundo tofauti ya mtiririko wa kazi kwa kutumia mfumo huu. Tutaangalia msimbo wa Python na .NET kwa kila mfano.

### Kisa cha 1: Mtiririko wa Kazi Rahisi wa Mfuatano

Huu ndio muundo rahisi zaidi, ambapo matokeo ya wakala mmoja hupitishwa moja kwa moja kwa mwingine. Katika hali yetu, hoteli ina `FrontDesk` wakala anayetoa pendekezo la safari, ambalo hukaguliwa na `Concierge` wakala.

*Mchoro wa FrontDesk -\> mtiririko wa kazi wa Concierge wa msingi.*

#### Usuli wa Hali

Msafiri anaomba pendekezo la mahali pa kutembelea Paris.

1.  Wakala wa `FrontDesk` anapendekeza kutembelea Jumba la Makumbusho la Louvre, kwa ufupi.
2.  Wakala wa `Concierge` hupokea pendekezo hili, kwa kuwa anatanguliza matukio halisi. Hulipitia na kutoa maoni, akipendekeza njia mbadala ya eneo husika isiyovutia watalii sana.

#### Uchambuzi wa Utekelezaji wa Python

Katika mfano wa Python, kwanza tunafafanua na kuunda mawakala hao wawili, kila mmoja akiwa na maagizo mahususi.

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

Kisha, `WorkflowBuilder` hutumiwa kuunda grafu. Kipengele cha `front_desk_agent` huanzisha mtiririko wa kazi na kupitisha jibu lake kwa `reviewer_agent`. Jibu la mkaguzi ndilo matokeo ya mtiririko wa kazi.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Hatimaye, mtiririko wa kazi hutekelezwa kwa kidokezo cha awali cha mtumiaji.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Uchambuzi wa Utekelezaji

Utekelezaji wa .NET hufuata mantiki inayofanana sana. Kwanza, viunga hufafanuliwa kwa majina na maagizo ya mawakala.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Mawakala wa .NET hushiriki mteja wa Responses unaotumia modeli kutoka kwenye mradi wa Microsoft Foundry. `WorkflowBuilder` huelekeza pendekezo la dawati la mapokezi kwa mkaguzi.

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

Kisha mtiririko wa kazi huendeshwa kwa ujumbe wa mtumiaji, na matokeo hutiririshwa kurudi.

### Kisa cha 2: Mtiririko wa Kazi wa Mfuatano wa Hatua Nyingi

Muundo huu hupanua mfuatano wa msingi kwa kujumuisha mawakala zaidi. Unafaa kwa michakato inayohitaji hatua nyingi za uboreshaji au ubadilishaji.

#### Usuli wa Hali

Mtumiaji anaomba makadirio ya bei ya fanicha kulingana na maelezo au picha ya sebule.

1.  **Wakala wa Mauzo**: Hutambua fanicha na kuunda orodha.
2.  **Wakala wa Bei**: Huchukua orodha ya bidhaa na kutoa uchanganuzi wa kina wa bei, ikijumuisha chaguo za bei nafuu, za wastani, na za kiwango cha juu.
3.  **Wakala wa Nukuu ya Bei**: Hupokea orodha yenye bei na kuiumbiza kuwa hati rasmi ya nukuu ya bei katika Markdown.

*Mchoro wa Mauzo -\> Bei -\> mtiririko wa kazi wa Nukuu ya Bei.*

#### Uchambuzi wa Utekelezaji wa Python

Mawakala watatu wanafafanuliwa, kila mmoja akiwa na jukumu maalumu. Mtiririko wa kazi huundwa kwa kutumia `add_edge` kuunda mnyororo: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Ingizo ni maelezo ya maandishi kuhusu chumba. Kila wakala hupitisha jibu lake kwa wakala anayefuata. Jibu la wakala wa nukuu ya bei ndilo matokeo ya mtiririko wa kazi.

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

#### .NET (C\#) Uchambuzi wa Utekelezaji

Mfano wa .NET unaiga toleo la Python. Mawakala watatu (`salesAgent`, `priceAgent`, `quoteAgent`) huundwa. Kipengele cha `WorkflowBuilder` huwaunganisha kwa mfuatano.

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

Ujumbe wa mtumiaji huundwa kwa kutumia data ya picha (kama baiti) pamoja na kidokezo cha maandishi. Mbinu ya `InProcessExecution.RunStreamingAsync` huanzisha mtiririko wa kazi, na matokeo ya mwisho hunaswa kutoka kwenye mtiririko.

### Kisa cha 3: Mtiririko wa Kazi Sambamba

Muundo huu hutumika pale kazi zinapoweza kufanywa kwa wakati mmoja ili kuokoa muda. Unahusisha "fan-out" kwa mawakala wengi na "fan-in" ili kukusanya matokeo.

#### Usuli wa Hali

Mtumiaji anaomba kupanga safari ya kwenda Seattle.

1.  **Msambazaji (Fan-Out)**: Ombi la mtumiaji hutumwa kwa mawakala wawili kwa wakati mmoja.
2.  **Wakala wa Utafiti**: Hutafiti vivutio, hali ya hewa, na mambo muhimu ya kuzingatia kwa safari ya kwenda Seattle mwezi Desemba.
3.  **Wakala wa Mpango**: Huunda kwa kujitegemea ratiba ya kina ya safari ya kila siku.
4.  **Mkusanyaji (Fan-In)**: Matokeo kutoka kwa mtafiti na mpangaji hukusanywa na kuwasilishwa pamoja kama matokeo ya mwisho.

*Mchoro wa mtiririko wa kazi sambamba wa Mtafiti na Mpangaji.*

#### Uchambuzi wa Utekelezaji wa Python

Daftari hutumia `InputDispatcher` kitekelezaji kutuma ombi lilelile kwa mawakala wote wawili. `WorkflowBuilder` kisha husambaza ujumbe huo kwa mawakala wote wawili na kuwateua kuwa vitekelezaji vya matokeo:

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

Mawakala wote wawili hupokea ombi la awali kila mmoja kivyake. Mpangaji huunda ratiba ya safari kutokana na ombi hilo; katika grafu hii, hawezi kutumia jibu la mtafiti. Tiririsha matukio ya matokeo ya mtiririko wa kazi ili kuweka lebo kwa kila jibu kwa kutumia `event.executor_id`; mpangilio wa kukamilika unaweza kubadilika, kwa hiyo usihitimishe maana kutokana na nafasi ya jibu.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ikiwa mpangaji anahitaji kutumia matokeo ya mtafiti, tumia kiunganishi cha mfuatano badala ya fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Grafu ya mfuatano hupitisha matokeo ya mtafiti kwa mpangaji kabla mpangaji hajaanza. Tazama [mfano wa mtiririko wa kazi wa mfuatano](#case-2-multi-step-sequential-workflow) kwa muundo huo.

#### .NET (C\#) Uchambuzi wa Utekelezaji

Katika .NET, muundo huu unahitaji ufafanuzi ulio wazi zaidi. Vitekelezaji maalum (`ConcurrentStartExecutor` na `ConcurrentAggregationExecutor`) huundwa ili kushughulikia mantiki ya fan-out na fan-in.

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

Kisha, `WorkflowBuilder` hutumia `AddFanOutEdge` na `AddFanInBarrierEdge` kuunda grafu kwa vitekelezaji hivi maalum na mawakala.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Kisa cha 4: Mtiririko wa Kazi Wenye Masharti

Mtiririko wa kazi wenye masharti huanzisha mantiki ya matawi, na kuuwezesha mfumo kufuata njia tofauti kulingana na matokeo ya kati.

#### Usuli wa Hali

Mtiririko huu wa kazi huendesha kiotomatiki uundaji na uchapishaji wa mafunzo ya kiufundi.

1.  **Wakala wa Uhamasishaji**: Huandika rasimu ya mafunzo kulingana na muhtasari na URL zilizotolewa.
2.  **Wakala wa Mkaguzi wa Maudhui**: Hukagua rasimu. Huchunguza kama idadi ya maneno inazidi maneno 200.
3.  **Tawi la Masharti**:
      * **Ikiidhinishwa (`Yes`)**: Mtiririko wa kazi huendelea hadi kwa `Publisher-Agent`.
      * **Ikikataliwa (`No`)**: Mtiririko wa kazi husimama na kutoa sababu ya kukataliwa.
4.  **Wakala wa Uchapishaji**: Rasimu ikiidhinishwa, wakala huyu huhifadhi maudhui kwenye faili ya Markdown.

#### Uchambuzi wa Utekelezaji wa Python

Mfano huu hutumia chaguo maalum la kukokotoa, `select_targets`, kutekeleza mantiki ya masharti. Chaguo hili la kukokotoa hupitishwa kwa `add_multi_selection_edge_group` na kuelekeza mtiririko wa kazi kulingana na sehemu ya `review_result` kutoka kwenye matokeo ya mkaguzi.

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

Vitekelezaji maalum kama vile `to_reviewer_result` hutumiwa kuchanganua matokeo ya JSON kutoka kwa mawakala na kuyabadilisha kuwa vipengee vyenye aina maalumu ambavyo chaguo la kukokotoa la uteuzi linaweza kukagua.

#### .NET (C\#) Uchambuzi wa Utekelezaji

Katika .NET, mwandishi wa rasimu hutumia muunganisho wa Grounding with Bing Search wa mradi. Jibu lenye muundo la mkaguzi huwa `ReviewResult`; masharti ya viunganishi vyenye aina maalumu huchagua mchapishaji wa Code Interpreter au notisi ya marekebisho.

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

Ni `Yes` hufikia `publishExecutor`; `No` hutuma sababu na rasimu ili virekebishwe. Kitekelezaji cha ukaguzi hukataa thamani nyingine yoyote.

## Hitimisho

Microsoft Agent Framework Workflow hutoa msingi imara na unaonyumbulika wa kuratibu mifumo changamano ya mawakala wengi. Kwa kutumia usanifu wake unaotegemea grafu na vipengele vyake vikuu, wasanidi wanaweza kubuni na kutekeleza mitiririko ya kazi ya hali ya juu katika Python na .NET. Iwe programu yako inahitaji uchakataji rahisi wa mfuatano, utekelezaji sambamba, au mantiki ya masharti inayobadilika, mfumo huu hutoa zana za kujenga suluhisho zenye uwezo, zinazoweza kupanuliwa, na salama kwa aina, zinazoendeshwa na AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->