# Kujenga Programu za Mawakala Wengi kwa Microsoft Agent Framework Workflow

Mafunzo haya yatakuongoza kuelewa na kujenga programu za mawakala wengi kwa kutumia Microsoft Agent Framework. Tutachunguza dhana kuu za mifumo ya mawakala wengi, tuchunguze kwa kina usanifu wa kipengele cha Workflow cha mfumo huu, na tufuate mifano ya vitendo katika Python na .NET kwa mifumo mbalimbali ya workflow.

### Mahitaji ya awali ya Microsoft Foundry kwa workflow ya masharti

Workflow ya masharti ya Somo la 8 inahitaji mradi wa Foundry wenye deployment inayotumia Responses API, matokeo yaliyopangwa, na zana zilizojengewa ndani za sampuli. Pia inahitaji rasilimali ya kulipia ya **Grounding with Bing Search** iliyounganishwa na mradi. Utambulisho ulioingia unahitaji ruhusa ya **Foundry User** kwenye mradi na ruhusa ya kutumia muunganisho wa Bing. Mwombe msimamizi wa mradi aliye na **Foundry Project Manager** aunde au abadili muunganisho huo. Fuata [Usanidi wa Kozi](../../../00-course-setup/README.md) kwa ajili ya kuingia kwenye Azure na usanidi wa muunganisho.

## 1\. Kuelewa Mifumo ya Mawakala Wengi

Wakala wa AI ni mfumo unaozidi uwezo wa Modeli Kubwa ya Lugha (LLM) ya kawaida. Unaweza kutambua mazingira yake, kufanya maamuzi, na kuchukua hatua ili kufikia malengo mahususi. Mfumo wa mawakala wengi huhusisha mawakala kadhaa wanaoshirikiana kutatua tatizo ambalo lingekuwa gumu au lisilowezekana kwa wakala mmoja kulishughulikia peke yake.

### Matukio ya Kawaida ya Matumizi

  * **Utatuzi wa Matatizo Changamano**: Kugawanya kazi kubwa (kwa mfano, kupanga tukio la kampuni nzima) kuwa kazi ndogo zinazoshughulikiwa na mawakala waliobobea (kwa mfano, wakala wa bajeti, wakala wa usafirishaji, wakala wa masoko).
  * **Wasaidizi wa Mtandaoni**: Wakala mkuu msaidizi anayekasimu kazi kama vile kupanga ratiba, utafiti, na kuweka nafasi kwa mawakala wengine waliobobea.
  * **Uundaji Otomatiki wa Maudhui**: Workflow ambapo wakala mmoja huandika rasimu ya maudhui, mwingine hukagua usahihi na mtindo wake, na wa tatu huyachapisha.

### Miundo ya Mawakala Wengi

Mifumo ya mawakala wengi inaweza kupangwa kwa miundo kadhaa, ambayo huamua jinsi wanavyotagusana:

  * **Mfuatano**: Mawakala hufanya kazi kwa mpangilio uliobainishwa mapema, kama mstari wa uzalishaji. Matokeo ya wakala mmoja huwa ingizo la anayefuata.
  * **Sambamba**: Mawakala hufanya kazi kwa wakati mmoja kwenye sehemu tofauti za kazi, kisha matokeo yao huunganishwa mwishoni.
  * **Yenye Masharti**: Workflow hufuata njia tofauti kulingana na matokeo ya wakala, sawa na kauli ya if-then-else.

## 2\. Usanifu wa Microsoft Agent Framework Workflow

Mfumo wa workflow wa Agent Framework ni injini ya hali ya juu ya uratibu iliyoundwa kusimamia mwingiliano changamano kati ya mawakala wengi. Umejengwa kwa usanifu unaotegemea grafu unaotumia [muundo wa utekelezaji wa mtindo wa Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), ambapo uchakataji hufanyika katika hatua zilizosawazishwa zinazoitwa "supersteps."

### Vipengele Vikuu

Usanifu huu unajumuisha sehemu kuu tatu:

1.  **Vitendaji**: Hivi ndivyo vitengo vya msingi vya uchakataji. Katika mifano yetu, `Agent` ni aina ya kitendaji. Kila kitendaji kinaweza kuwa na vidhibiti ujumbe vingi vinavyoitwa kiotomatiki kulingana na aina ya ujumbe uliopokelewa.
2.  **Viunganishi**: Hivi hubainisha njia zinazopitiwa na ujumbe kati ya vitekelezaji. Viunganishi vinaweza kuwa na masharti, na hivyo kuruhusu uelekezaji wa taarifa unaobadilika kupitia grafu ya workflow.
3.  **Workflow**: Kipengele hiki huratibu mchakato mzima, kikisimamia vitekelezaji, viunganishi, na mtiririko mzima wa utekelezaji. Huhakikisha ujumbe unachakatwa kwa mpangilio sahihi na hutiririsha matukio kwa ajili ya ufuatiliaji.

*Mchoro unaoonyesha vipengele vikuu vya mfumo wa workflow.*

Muundo huu huruhusu kujenga programu imara na zinazoweza kukua kwa kutumia miundo ya msingi kama vile minyororo ya mfuatano, fan-out/fan-in kwa uchakataji sambamba, na mantiki ya switch-case kwa mtiririko wenye masharti.

## 3\. Mifano ya Vitendo na Uchambuzi wa Msimbo

Sasa, tuchunguze jinsi ya kutekeleza miundo tofauti ya workflow kwa kutumia mfumo huu. Tutaangalia msimbo wa Python na .NET kwa kila mfano.

### Kisa cha 1: Workflow ya Mfuatano ya Msingi

Huu ndio muundo rahisi zaidi, ambapo matokeo ya wakala mmoja hupitishwa moja kwa moja kwa mwingine. Katika hali yetu, wakala wa hoteli `FrontDesk` hutoa pendekezo la safari, kisha hukaguliwa na wakala `Concierge`.

*Mchoro wa workflow ya msingi ya FrontDesk -\> Concierge.*

#### Usuli wa Hali

Msafiri anaomba pendekezo la kutembelea Paris.

1.  Wakala wa `FrontDesk`, aliyebuniwa kujibu kwa ufupi, anapendekeza kutembelea Jumba la Makumbusho la Louvre.
2.  Wakala wa `Concierge`, anayethamini zaidi matukio halisi, hupokea pendekezo hilo. Hukagua pendekezo na kutoa maoni, akipendekeza mbadala wa karibu zaidi na wenye watalii wachache.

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

Kisha, `WorkflowBuilder` hutumika kuunda grafu. `front_desk_agent` huwekwa kama sehemu ya kuanzia, na kiunganishi huundwa ili kuunganisha matokeo yake na `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Hatimaye, workflow hutekelezwa kwa kutumia agizo la awali la mtumiaji.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Uchambuzi wa Utekelezaji wa .NET (C\#)

Utekelezaji wa .NET hufuata mantiki inayofanana sana. Kwanza, konstanti hufafanuliwa kwa majina na maagizo ya mawakala.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Mawakala wa .NET hushiriki kiteja cha Responses kinachotumia modeli kutoka kwa mradi wa Microsoft Foundry. `WorkflowBuilder` huelekeza pendekezo la dawati la mapokezi kwa mkaguzi.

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

Kisha workflow huendeshwa kwa ujumbe wa mtumiaji, na matokeo hutiririshwa kurudi.

### Kisa cha 2: Workflow ya Mfuatano ya Hatua Nyingi

Muundo huu hupanua mfuatano wa msingi ili kujumuisha mawakala zaidi. Unafaa kwa michakato inayohitaji hatua nyingi za uboreshaji au ugeuzaji.

#### Usuli wa Hali

Mtumiaji anatuma picha ya sebule na kuomba makadirio ya gharama ya fanicha.

1.  **Sales-Agent**: Hutambua fanicha kwenye picha na kuunda orodha.
2.  **Price-Agent**: Huchukua orodha ya vitu na kutoa uchanganuzi wa kina wa bei, ikijumuisha chaguo za bei nafuu, za kati, na za gharama ya juu.
3.  **Quote-Agent**: Hupokea orodha yenye bei na kuipanga kuwa hati rasmi ya makadirio ya gharama katika Markdown.

*Mchoro wa workflow ya Sales -\> Price -\> Quote.*

#### Uchambuzi wa Utekelezaji wa Python

Mawakala watatu hufafanuliwa, kila mmoja akiwa na jukumu lake maalumu. Workflow huundwa kwa kutumia `add_edge` kutengeneza mnyororo: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Ingizo ni `ChatMessage` inayojumuisha maandishi na URI ya picha. Mfumo hushughulikia kupitisha matokeo ya kila wakala kwa anayefuata katika mfuatano hadi makadirio ya mwisho ya gharama yatengenezwe.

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

#### Uchambuzi wa Utekelezaji wa .NET (C\#)

Mfano wa .NET unaakisi toleo la Python. Mawakala watatu (`salesAgent`, `priceAgent`, `quoteAgent`) huundwa. `WorkflowBuilder` huwaunganisha kwa mfuatano.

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

Ujumbe wa mtumiaji huundwa ukiwa na data ya picha (kama baiti) na agizo la maandishi. Mbinu ya `InProcessExecution.RunStreamingAsync` huanzisha workflow, na matokeo ya mwisho hukusanywa kutoka kwenye mtiririko.

### Kisa cha 3: Workflow Sambamba

Muundo huu hutumika wakati kazi zinaweza kufanywa kwa wakati mmoja ili kuokoa muda. Unahusisha "fan-out" kwa mawakala wengi na "fan-in" ili kuunganisha matokeo.

#### Usuli wa Hali

Mtumiaji anaomba kupanga safari ya kwenda Seattle.

1.  **Dispatcher (Fan-Out)**: Ombi la mtumiaji hutumwa kwa mawakala wawili kwa wakati mmoja.
2.  **Researcher-Agent**: Hufanya utafiti kuhusu vivutio, hali ya hewa, na mambo muhimu ya kuzingatia kwa safari ya kwenda Seattle mwezi Desemba.
3.  **Plan-Agent**: Kwa kujitegemea huunda ratiba ya kina ya safari ya siku baada ya siku.
4.  **Aggregator (Fan-In)**: Matokeo ya mtafiti na mpangaji hukusanywa na kuwasilishwa pamoja kama matokeo ya mwisho.

*Mchoro wa workflow sambamba ya Researcher na Planner.*

#### Uchambuzi wa Utekelezaji wa Python

Daftari hutumia kitendaji cha `InputDispatcher` kutuma ombi lilelile kwa mawakala wote wawili. Kisha `WorkflowBuilder` hugawa ujumbe huo kwa mawakala wote wawili na kuwateua kuwa vitekelezaji vya matokeo:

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

Mawakala wote wawili hupokea ombi la awali kila mmoja kivyake. Mpangaji huunda ratiba ya safari kutokana na ombi hilo; hawezi kutumia jibu la mtafiti katika grafu hii. Tiririsha matukio ya matokeo ya workflow ili kuweka lebo kwa kila jibu kwa kutumia `event.executor_id` yake; mpangilio wa kukamilika unaweza kutofautiana, kwa hivyo usitoe maana kulingana na nafasi ya jibu.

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

Grafu ya mfuatano hupitisha matokeo ya mtafiti kwa mpangaji kabla mpangaji hajaanza kufanya kazi. Tazama [mfano wa workflow ya mfuatano](#case-2-multi-step-sequential-workflow) kwa muundo huu.

#### Uchambuzi wa Utekelezaji wa .NET (C\#)

Katika .NET, muundo huu unahitaji ufafanuzi ulio wazi zaidi. Vitekelezaji maalumu (`ConcurrentStartExecutor` na `ConcurrentAggregationExecutor`) huundwa ili kushughulikia mantiki ya fan-out na fan-in.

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

Kisha `WorkflowBuilder` hutumia `AddFanOutEdge` na `AddFanInBarrierEdge` kuunda grafu yenye vitekelezaji maalumu na mawakala hawa.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Kisa cha 4: Workflow Yenye Masharti

Workflow zenye masharti huleta mantiki ya matawi, na kuruhusu mfumo kufuata njia tofauti kulingana na matokeo ya kati.

#### Usuli wa Hali

Workflow hii huendesha kiotomatiki uundaji na uchapishaji wa mafunzo ya kiufundi.

1.  **Evangelist-Agent**: Huandika rasimu ya mafunzo kulingana na muhtasari na URL zilizotolewa.
2.  **ContentReviewer-Agent**: Hukagua rasimu. Huangalia ikiwa idadi ya maneno inazidi maneno 200.
3.  **Tawi la Masharti**:
      * **Ikiidhinishwa (`Yes`)**: Workflow huendelea hadi kwa `Publisher-Agent`.
      * **Ikikataliwa (`No`)**: Workflow husimama na kutoa sababu ya kukataliwa.
4.  **Publisher-Agent**: Rasimu ikiidhinishwa, wakala huyu huhifadhi maudhui kwenye faili ya Markdown.

#### Uchambuzi wa Utekelezaji wa Python

Mfano huu hutumia kitendakazi maalumu, `select_targets`, kutekeleza mantiki ya masharti. Kitendakazi hiki hupitishwa kwa `add_multi_selection_edge_group` na kuelekeza workflow kulingana na sehemu ya `review_result` kutoka kwenye matokeo ya mkaguzi.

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

Vitekelezaji maalumu kama `to_reviewer_result` hutumika kuchanganua matokeo ya JSON kutoka kwa mawakala na kuyageuza kuwa vitu vyenye aina maalumu ambavyo kitendakazi cha uteuzi kinaweza kukagua.

#### Uchambuzi wa Utekelezaji wa .NET (C\#)

Katika .NET, mwandishi wa rasimu hutumia muunganisho wa Grounding with Bing Search wa mradi. Jibu lililopangwa la mkaguzi huwa `ReviewResult`; masharti ya viunganishi vyenye aina maalumu huchagua mchapishaji wa Code Interpreter au taarifa ya marekebisho.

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

Ni `Yes` pekee inayofikia `publishExecutor`; `No` hutuma sababu na rasimu ili virekebishwe. Kitendaji cha ukaguzi hukataa thamani nyingine yoyote.

## Hitimisho

Microsoft Agent Framework Workflow hutoa msingi imara na unaobadilika wa kuratibu mifumo changamano ya mawakala wengi. Kwa kutumia usanifu wake unaotegemea grafu na vipengele vyake vikuu, wasanidi programu wanaweza kubuni na kutekeleza workflow za kisasa katika Python na .NET. Iwe programu yako inahitaji uchakataji rahisi wa mfuatano, utekelezaji sambamba, au mantiki ya masharti inayobadilika, mfumo huu hutoa zana za kujenga suluhisho zenye nguvu, zinazoweza kukua, na salama kwa aina za data zinazoendeshwa na AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->