# Pagbuo ng mga Multi-Agent Application gamit ang Microsoft Agent Framework Workflow

Gagabayan ka ng tutorial na ito sa pag-unawa at pagbuo ng mga multi-agent application gamit ang Microsoft Agent Framework. Susuriin natin ang mga pangunahing konsepto ng mga multi-agent system, tatalakayin nang mas malalim ang arkitektura ng Workflow component ng framework, at susundan ang mga praktikal na halimbawa sa Python at .NET para sa iba't ibang pattern ng workflow.

### Mga kinakailangan sa Microsoft Foundry para sa conditional workflow

Nangangailangan ang conditional workflow ng Lesson 8 ng Foundry project na may deployment na sumusuporta sa Responses API, structured output, at mga built-in na tool ng sample. Nangangailangan din ito ng bayad na **Grounding with Bing Search** resource na nakakonekta sa project. Kailangan ng naka-sign in na identity ang **Foundry User** role sa project at pahintulot na gamitin ang koneksyon sa Bing. Hilingin sa project administrator na may **Foundry Project Manager** role na gumawa o magpalit ng koneksyon. Sundin ang [Course Setup](../../../00-course-setup/README.md) para sa pag-sign in sa Azure at pag-set up ng koneksyon.

## 1\. Pag-unawa sa mga Multi-Agent System

Ang AI Agent ay isang sistemang higit pa ang kakayahan kaysa sa karaniwang Large Language Model (LLM). Kaya nitong umunawa sa kapaligiran nito, magpasya, at kumilos upang makamit ang mga partikular na layunin. Binubuo ang multi-agent system ng ilang agent na nagtutulungan upang lutasin ang problemang mahirap o imposibleng hawakan ng iisang agent lamang.

### Mga Karaniwang Sitwasyon sa Application

  * **Paglutas ng mga Kumplikadong Problema**: Paghahati ng malaking gawain (hal., pagpaplano ng isang event para sa buong kumpanya) sa mas maliliit na subtask na pangangasiwaan ng mga espesyalisadong agent (hal., agent para sa badyet, agent para sa logistics, agent para sa marketing).
  * **Mga Virtual Assistant**: Isang pangunahing assistant agent na nag-uutos ng mga gawain gaya ng pag-iiskedyul, pananaliksik, at pagpapareserba sa iba pang espesyalisadong agent.
  * **Awtomatikong Paglikha ng Nilalaman**: Isang workflow kung saan gumagawa ng burador ng nilalaman ang isang agent, sinusuri naman ito ng isa pa para sa katumpakan at tono, at inilalathala ito ng ikatlo.

### Mga Pattern ng Multi-Agent

Maaaring isaayos ang mga multi-agent system sa ilang pattern na nagtatakda kung paano sila nag-uugnayan:

  * **Sunud-sunod**: Gumagawa ang mga agent ayon sa paunang itinakdang pagkakasunod-sunod, gaya ng linya ng pagpupulong. Nagiging input ng susunod na agent ang output ng isang agent.
  * **Sabay-sabay**: Gumagawa nang magkakasabay ang mga agent sa magkakaibang bahagi ng gawain, at pinagsasama-sama ang kanilang mga resulta sa dulo.
  * **May Kondisyon**: Dumaraan ang workflow sa magkakaibang landas batay sa output ng isang agent, na kahawig ng pahayag na if-then-else.

## 2\. Arkitektura ng Microsoft Agent Framework Workflow

Ang sistema ng workflow ng Agent Framework ay isang makabagong orchestration engine na idinisenyo upang pamahalaan ang masalimuot na interaksiyon sa pagitan ng maraming agent. Binuo ito batay sa arkitekturang graph na gumagamit ng [modelo ng pagpapatupad na istilong Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), kung saan nagaganap ang pagproseso sa magkakasabay na hakbang na tinatawag na "superstep."

### Mga Pangunahing Component

Binubuo ang arkitektura ng tatlong pangunahing bahagi:

1.  **Mga Executor**: Ito ang mga pangunahing yunit ng pagproseso. Sa mga halimbawa natin, isang uri ng executor ang `Agent`. Maaaring magkaroon ang bawat executor ng maraming message handler na awtomatikong tinatawag batay sa uri ng natanggap na mensahe.
2.  **Mga Edge**: Tinutukoy ng mga ito ang landas na tinatahak ng mga mensahe sa pagitan ng mga executor. Maaaring may mga kondisyon ang mga edge, na nagbibigay-daan sa dinamikong pagruruta ng impormasyon sa graph ng workflow.
3.  **Workflow**: Inaayos ng component na ito ang buong proseso, pinamamahalaan ang mga executor at edge, pati na ang pangkalahatang daloy ng pagpapatupad. Tinitiyak nitong napoproseso ang mga mensahe sa tamang pagkakasunod-sunod at nagsi-stream ito ng mga event para sa observability.

*Isang diagram na nagpapakita ng mga pangunahing component ng sistema ng workflow.*

Nagbibigay-daan ang istrukturang ito sa pagbuo ng matatag at nasusukat na mga application gamit ang mga pangunahing pattern gaya ng sunud-sunod na chain, fan-out/fan-in para sa magkakasabay na pagproseso, at switch-case logic para sa mga conditional flow.

## 3\. Mga Praktikal na Halimbawa at Pagsusuri ng Code

Ngayon, tingnan natin kung paano magpatupad ng iba't ibang pattern ng workflow gamit ang framework. Susuriin natin ang code sa Python at .NET para sa bawat halimbawa.

### Kaso 1: Pangunahing Sunud-sunod na Workflow

Ito ang pinakasimpleng pattern, kung saan direktang ipinapasa ang output ng isang agent sa isa pa. Kabilang sa sitwasyon natin ang isang hotel `FrontDesk` agent na nagbibigay ng rekomendasyon sa paglalakbay, na susuriin naman ng isang `Concierge` agent.

*Diagram ng pangunahing workflow ng FrontDesk -\> Concierge.*

#### Kaligiran ng Sitwasyon

Humihingi ng rekomendasyon sa Paris ang isang manlalakbay.

1.  Iminumungkahi ng `FrontDesk` agent, na idinisenyo para maging maikli, ang pagbisita sa Louvre Museum.
2.  Tumatanggap ng mungkahing ito ang `Concierge` agent, na mas nagpapahalaga sa mga tunay at lokal na karanasan. Sinusuri nito ang rekomendasyon at nagbibigay ng puna, at nagmumungkahi ng mas lokal at hindi gaanong panturistang alternatibo.

#### Pagsusuri sa Implementasyon ng Python

Sa halimbawa ng Python, una nating tutukuyin at gagawin ang dalawang agent, bawat isa ay may mga partikular na tagubilin.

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

Susunod, ginagamit ang `WorkflowBuilder` upang buuin ang graph. Itinatakda ang `front_desk_agent` bilang panimulang punto, at gumagawa ng edge upang ikonekta ang output nito sa `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Sa huli, isinasagawa ang workflow gamit ang paunang prompt ng user.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Pagsusuri sa Implementasyon ng .NET (C\#)

Halos kapareho ang lohika ng implementasyon sa .NET. Una, tinutukoy ang mga constant para sa mga pangalan at tagubilin ng mga agent.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Gumagamit ang mga .NET agent ng iisang model-backed Responses client mula sa Microsoft Foundry project. Iniruruta ng `WorkflowBuilder` ang rekomendasyon ng front desk sa tagasuri.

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

Pagkatapos, pinapatakbo ang workflow gamit ang mensahe ng user, at sini-stream pabalik ang mga resulta.

### Kaso 2: Sunud-sunod na Workflow na Maraming Hakbang

Pinalalawak ng pattern na ito ang pangunahing pagkakasunod-sunod upang magsama ng higit pang agent. Mainam ito para sa mga prosesong nangangailangan ng maraming yugto ng pagpipino o pagbabago.

#### Kaligiran ng Sitwasyon

Nagbibigay ang isang user ng larawan ng sala at humihingi ng sipi ng presyo para sa mga muwebles.

1.  **Sales-Agent**: Tinutukoy ang mga muwebles sa larawan at gumagawa ng listahan.
2.  **Price-Agent**: Kinukuha ang listahan ng mga gamit at nagbibigay ng detalyadong paghahati-hati ng presyo, kasama ang mga opsiyong pangbadyet, panggitnang hanay, at premium.
3.  **Quote-Agent**: Tumatanggap ng listahan na may mga presyo at inaayos ito bilang pormal na dokumento ng sipi ng presyo sa Markdown.

*Diagram ng workflow na Sales -\> Price -\> Quote.*

#### Pagsusuri sa Implementasyon ng Python

Tinutukoy ang tatlong agent, bawat isa ay may espesyalisadong papel. Binubuo ang workflow gamit ang `add_edge` upang gumawa ng chain: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Isang `ChatMessage` ang input na naglalaman ng teksto at URI ng larawan. Pinangangasiwaan ng framework ang pagpapasa ng output ng bawat agent sa susunod na agent sa pagkakasunod-sunod hanggang magawa ang huling sipi ng presyo.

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

#### Pagsusuri sa Implementasyon ng .NET (C\#)

Katulad ng bersiyon sa Python ang halimbawa sa .NET. Ginagawa ang tatlong agent (`salesAgent`, `priceAgent`, `quoteAgent`). Iniuugnay sila ng `WorkflowBuilder` nang sunud-sunod.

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

Binubuo ang mensahe ng user gamit ang datos ng larawan (bilang mga byte) at ang text prompt. Sinisimulan ng paraang `InProcessExecution.RunStreamingAsync` ang workflow, at kinukuha ang huling output mula sa stream.

### Kaso 3: Sabay-sabay na Workflow

Ginagamit ang pattern na ito kapag maaaring isagawa nang sabay-sabay ang mga gawain upang makatipid ng oras. Kabilang dito ang "fan-out" papunta sa maraming agent at "fan-in" upang pagsama-samahin ang mga resulta.

#### Kaligiran ng Sitwasyon

Humihiling ang isang user ng pagpaplano ng biyahe papuntang Seattle.

1.  **Dispatcher (Fan-Out)**: Ipinapadala nang sabay sa dalawang agent ang kahilingan ng user.
2.  **Researcher-Agent**: Nagsasaliksik tungkol sa mga atraksyon, lagay ng panahon, at mahahalagang dapat isaalang-alang sa biyahe papuntang Seattle sa Disyembre.
3.  **Plan-Agent**: Malayang gumagawa ng detalyadong itinerary ng biyahe para sa bawat araw.
4.  **Aggregator (Fan-In)**: Kinokolekta at ipinapakita nang magkakasama ang mga output mula sa researcher at planner bilang huling resulta.

*Diagram ng sabay-sabay na workflow ng Researcher at Planner.*

#### Pagsusuri sa Implementasyon ng Python

Gumagamit ang notebook ng `InputDispatcher` executor upang ipadala ang iisang kahilingan sa dalawang agent. Pagkatapos, ipinapamahagi ng `WorkflowBuilder` ang mensaheng iyon sa dalawa at itinatakda ang parehong agent bilang mga output executor:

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

Tumatanggap nang magkakahiwalay ang dalawang agent ng orihinal na kahilingan. Gumagawa ang planner ng itinerary mula sa kahilingang iyon; hindi nito magagamit ang tugon ng researcher sa graph na ito. I-stream ang mga output event ng workflow upang lagyan ng label ang bawat sagot gamit ang `event.executor_id` nito; maaaring mag-iba ang pagkakasunod-sunod ng pagkumpleto, kaya huwag bigyang-kahulugan ang mga sagot batay sa posisyon ng mga ito.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Kung kailangang gamitin ng planner ang mga natuklasan ng researcher, gumamit ng sunud-sunod na edge sa halip na fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Ipinapasa ng sunud-sunod na graph ang output ng researcher sa planner bago tumakbo ang planner. Tingnan ang [halimbawa ng sunud-sunod na workflow](#case-2-multi-step-sequential-workflow) para sa pattern.

#### Pagsusuri sa Implementasyon ng .NET (C\#)

Sa .NET, nangangailangan ang pattern na ito ng mas tahasang pagtukoy. Gumagawa ng mga custom executor (`ConcurrentStartExecutor` at `ConcurrentAggregationExecutor`) upang pangasiwaan ang lohika ng fan-out at fan-in.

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

Pagkatapos, ginagamit ng `WorkflowBuilder` ang `AddFanOutEdge` at `AddFanInBarrierEdge` upang buuin ang graph gamit ang mga custom executor na ito at ang mga agent.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Kaso 4: Conditional Workflow

Nagdaragdag ang mga conditional workflow ng branching logic, kaya maaaring dumaan ang system sa magkakaibang landas batay sa mga pansamantalang resulta.

#### Kaligiran ng Sitwasyon

Ina-automate ng workflow na ito ang paggawa at paglalathala ng isang teknikal na tutorial.

1.  **Evangelist-Agent**: Gumagawa ng burador ng tutorial batay sa ibinigay na outline at mga URL.
2.  **ContentReviewer-Agent**: Sinusuri ang burador. Tinitingnan nito kung lampas sa 200 salita ang bilang ng salita.
3.  **Conditional Branch**:
      * **Kung Aprubado (`Yes`)**: Magpapatuloy ang workflow sa `Publisher-Agent`.
      * **Kung Tinanggihan (`No`)**: Hihinto ang workflow at ilalabas ang dahilan ng pagtanggi.
4.  **Publisher-Agent**: Kung aprubado ang burador, ise-save ng agent na ito ang nilalaman sa isang Markdown file.

#### Pagsusuri sa Implementasyon ng Python

Gumagamit ang halimbawang ito ng custom function na `select_targets` upang ipatupad ang conditional logic. Ipinapasa ang function na ito sa `add_multi_selection_edge_group` at itinuturo nito ang workflow batay sa field na `review_result` mula sa output ng reviewer.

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

Ginagamit ang mga custom executor gaya ng `to_reviewer_result` upang suriin ang JSON output mula sa mga agent at i-convert ito sa mga strongly-typed na object na maaaring siyasatin ng selection function.

#### Pagsusuri sa Implementasyon ng .NET (C\#)

Sa .NET, gumagamit ang tagabuo ng burador ng koneksyon sa project na Grounding with Bing Search. Nagiging `ReviewResult` ang structured response ng reviewer; pinipili ng mga kondisyong typed sa edge ang publisher na Code Interpreter o ang abiso para sa rebisyon.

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

Ang `Yes` lamang ang nakakarating sa `publishExecutor`; ipinapadala ng `No` pabalik ang dahilan at burador para rebisahin. Tinatanggihan ng review executor ang anumang iba pang value.

## Konklusyon

Nagbibigay ang Microsoft Agent Framework Workflow ng matatag at nababagong pundasyon para sa pagsasaayos ng masalimuot at multi-agent na mga system. Sa paggamit ng arkitekturang graph nito at ng mga pangunahing component, makapagdidisenyo at makapagpapatupad ang mga developer ng mga sopistikadong workflow sa Python at .NET. Nangangailangan man ang application mo ng simpleng sunud-sunod na pagproseso, sabay-sabay na pagpapatupad, o dinamikong conditional logic, nag-aalok ang framework ng mga tool para makabuo ng makapangyarihan, nasusukat, at type-safe na mga solusyong pinapagana ng AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->