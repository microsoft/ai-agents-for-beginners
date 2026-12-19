# Pagbuo ng mga Multi-Agent na Application gamit ang Microsoft Agent Framework Workflow

Gagabayan ka ng tutorial na ito sa pag-unawa at pagbuo ng mga multi-agent na application gamit ang Microsoft Agent Framework. Tatalakayin natin ang mga pangunahing konsepto ng mga multi-agent system, susuriin nang mas malalim ang arkitektura ng Workflow component ng framework, at titingnan ang mga praktikal na halimbawa sa Python at .NET para sa iba't ibang pattern ng workflow.

### Mga kinakailangan sa Microsoft Foundry para sa conditional workflow

Nangangailangan ang conditional workflow ng Lesson 8 ng Foundry project na may deployment na sumusuporta sa Responses API, structured output, at mga built-in na tool ng sample. Nangangailangan din ito ng bayad na **Grounding with Bing Search** resource na nakakonekta sa project. Kailangan ng naka-sign in na identity ang pahintulot na **Foundry User** sa project at pahintulot na gamitin ang koneksyon sa Bing. Hilingin sa isang project administrator na may **Foundry Project Manager** na gumawa o magbago ng koneksyon. Sundin ang [Pag-setup ng Kurso](../../../00-course-setup/README.md) para sa pag-sign in sa Azure at pag-setup ng koneksyon.

## 1\. Pag-unawa sa mga Multi-Agent System

Ang AI Agent ay isang sistema na higit pa sa mga kakayahan ng isang karaniwang Large Language Model (LLM). Nakakaramdam ito sa kapaligiran, nakapagpapasya, at kumikilos upang makamit ang mga partikular na layunin. Kabilang sa isang multi-agent system ang ilang agent na nagtutulungan upang lutasin ang problemang mahirap o imposibleng harapin ng iisang agent lamang.

### Mga Karaniwang Sitwasyon ng Application

  * **Paglutas ng Masalimuot na Problema**: Paghahati ng malaking gawain (hal., pagpaplano ng isang kaganapan para sa buong kumpanya) sa mas maliliit na subtask na pinangangasiwaan ng mga espesyalisadong agent (hal., agent para sa badyet, agent para sa logistik, agent para sa marketing).
  * **Mga Virtual Assistant**: Isang pangunahing assistant agent na nagtatalaga sa iba pang espesyalisadong agent ng mga gawain tulad ng pag-iiskedyul, pananaliksik, at pagbu-book.
  * **Awtomatikong Paglikha ng Nilalaman**: Isang workflow kung saan bumubuo ng draft ng nilalaman ang isang agent, sinusuri naman ito ng isa pa para sa katumpakan at tono, at inilalathala ito ng ikatlo.

### Mga Pattern ng Multi-Agent

Maaaring isaayos ang mga multi-agent system sa ilang pattern na nagtatakda kung paano nagkakaugnayan ang mga ito:

  * **Sunud-sunod**: Gumagawa ang mga agent ayon sa paunang itinakdang pagkakasunod-sunod, gaya ng linya ng assembly. Nagiging input ng susunod na agent ang output ng isang agent.
  * **Sabay-sabay**: Gumagawa nang magkakasabay ang mga agent sa iba't ibang bahagi ng isang gawain, at pinagsasama-sama ang kanilang mga resulta sa huli.
  * **May kondisyon**: Iba't ibang landas ang sinusundan ng workflow batay sa output ng isang agent, katulad ng pahayag na if-then-else.

## 2\. Arkitektura ng Workflow ng Microsoft Agent Framework

Isang advanced na orchestration engine ang workflow system ng Agent Framework na idinisenyo upang pamahalaan ang masalimuot na ugnayan ng maraming agent. Nakabatay ito sa arkitekturang graph na gumagamit ng [modelo ng pagpapatupad na istilong Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), kung saan nagaganap ang pagproseso sa magkakasabay na hakbang na tinatawag na "superstep."

### Mga Pangunahing Bahagi

Binubuo ang arkitektura ng tatlong pangunahing bahagi:

1.  **Mga Executor**: Ito ang mga pangunahing yunit ng pagproseso. Sa aming mga halimbawa, ang isang `Agent` ay isang uri ng executor. Maaaring magkaroon ang bawat executor ng maraming message handler na awtomatikong tinatawag batay sa uri ng natanggap na mensahe.
2.  **Mga Edge**: Itinatakda ng mga ito ang landas na tinatahak ng mga mensahe sa pagitan ng mga executor. Maaaring lagyan ng mga kondisyon ang mga edge, na nagbibigay-daan sa dinamikong pagruruta ng impormasyon sa graph ng workflow.
3.  **Workflow**: Inaayos ng component na ito ang buong proseso, pinamamahalaan ang mga executor at edge, pati na ang pangkalahatang daloy ng pagpapatupad. Tinitiyak nitong napoproseso ang mga mensahe sa tamang pagkakasunod-sunod at nag-i-stream ito ng mga event para sa observability.

*Diagram na nagpapakita ng mga pangunahing bahagi ng workflow system.*

Nagbibigay-daan ang estrukturang ito sa pagbuo ng matatag at nasusukat na mga application gamit ang mga pangunahing pattern gaya ng mga sunud-sunod na chain, fan-out/fan-in para sa sabayang pagproseso, at lohika ng switch-case para sa mga conditional flow.

## 3\. Mga Praktikal na Halimbawa at Pagsusuri ng Code

Suriin naman natin kung paano magpatupad ng iba't ibang pattern ng workflow gamit ang framework. Titingnan natin ang code sa Python at .NET para sa bawat halimbawa.

### Kaso 1: Pangunahing Sunud-sunod na Workflow

Ito ang pinakasimpleng pattern, kung saan direktang ipinapasa ang output ng isang agent sa isa pa. Sa aming sitwasyon, may hotel `FrontDesk` agent na nagbibigay ng rekomendasyon sa paglalakbay, na susuriin naman ng isang `Concierge` agent.

*Diagram ng pangunahing workflow ng FrontDesk -\> Concierge.*

#### Kaligiran ng Sitwasyon

Humihingi ang isang manlalakbay ng rekomendasyon para sa Paris.

1.  Ang `FrontDesk` agent, na idinisenyo upang maging maikli, ay nagmumungkahi ng pagbisita sa Louvre Museum.
2.  Ang `Concierge` agent, na nagbibigay-priyoridad sa mga tunay at lokal na karanasan, ay tumatanggap ng mungkahing ito. Sinusuri nito ang rekomendasyon at nagbibigay ng puna, kasama ang mungkahing mas lokal at hindi gaanong dinarayo ng mga turista.

#### Pagsusuri sa Implementasyon ng Python

Sa halimbawa sa Python, una naming itinatakda at ginagawa ang dalawang agent, na bawat isa ay may partikular na mga tagubilin.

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

Susunod, ginagamit ang `WorkflowBuilder` upang buuin ang graph. Sinisimulan ng `front_desk_agent` ang workflow at ipinapasa ang tugon nito sa `reviewer_agent`. Output ng workflow ang tugon ng tagasuri.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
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

#### .NET (C\#) Pagsusuri sa Implementasyon

Halos kapareho ng lohika ang sinusunod ng implementasyon sa .NET. Una, itinatakda ang mga constant para sa mga pangalan at tagubilin ng mga agent.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Iisang Responses client na gumagamit ng modelo mula sa Microsoft Foundry project ang ginagamit ng mga .NET agent. `WorkflowBuilder` niruruta ang rekomendasyon ng front desk sa tagasuri.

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

Pagkatapos, pinapatakbo ang workflow gamit ang mensahe ng user at ini-stream pabalik ang mga resulta.

### Kaso 2: Sunud-sunod na Workflow na may Maraming Hakbang

Pinalalawak ng pattern na ito ang pangunahing pagkakasunod-sunod upang magsama ng mas maraming agent. Mainam ito para sa mga prosesong nangangailangan ng maraming yugto ng pagpipino o pagbabago.

#### Kaligiran ng Sitwasyon

Humihingi ang isang user ng sipi ng presyo ng muwebles batay sa paglalarawan o larawan ng sala.

1.  **Sales-Agent**: Tinutukoy ang mga muwebles at gumagawa ng listahan ng mga ito.
2.  **Price-Agent**: Kinukuha ang listahan ng mga item at nagbibigay ng detalyadong paghahati-hati ng presyo, kabilang ang mga opsiyong pang-budget, pangkaraniwan, at premium.
3.  **Quote-Agent**: Tinatanggap ang listahang may presyo at inaayos ito bilang pormal na dokumento ng sipi sa Markdown.

*Diagram ng workflow ng Sales -\> Price -\> Quote.*

#### Pagsusuri sa Implementasyon ng Python

Tinutukoy ang tatlong agent na bawat isa ay may espesyalisadong tungkulin. Binubuo ang workflow gamit ang `add_edge` upang gumawa ng chain: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Paglalarawan sa text ng kuwarto ang input. Ipinapasa ng bawat agent ang tugon nito sa susunod na agent. Output ng workflow ang tugon ng quote agent.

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

#### .NET (C\#) Pagsusuri sa Implementasyon

Ginagaya ng halimbawa sa .NET ang bersyon sa Python. Tatlong agent ang (`salesAgent`, `priceAgent`, `quoteAgent`) ginagawa. Pinagdurugtong sila ng `WorkflowBuilder` nang sunud-sunod.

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

Binubuo ang mensahe ng user gamit ang parehong datos ng larawan (bilang mga byte) at ang text prompt. Sinisimulan ng paraang `InProcessExecution.RunStreamingAsync` ang workflow, at kinukuha ang pinal na output mula sa stream.

### Kaso 3: Sabayang Workflow

Ginagamit ang pattern na ito kapag maaaring isagawa nang sabay-sabay ang mga gawain upang makatipid ng oras. Kabilang dito ang "fan-out" sa maraming agent at "fan-in" upang pagsama-samahin ang mga resulta.

#### Kaligiran ng Sitwasyon

Humihiling ang isang user ng pagpaplano ng biyahe papuntang Seattle.

1.  **Dispatcher (Fan-Out)**: Ipinapadala nang sabay-sabay ang kahilingan ng user sa dalawang agent.
2.  **Researcher-Agent**: Sinasaliksik ang mga atraksyon, lagay ng panahon, at mahahalagang dapat isaalang-alang sa biyahe papuntang Seattle sa Disyembre.
3.  **Plan-Agent**: Hiwalay na gumagawa ng detalyadong itinerary ng biyahe para sa bawat araw.
4.  **Aggregator (Fan-In)**: Kinokolekta ang mga output ng researcher at planner at inilalahad ang mga ito nang magkakasama bilang pinal na resulta.

*Diagram ng sabayang workflow ng Researcher at Planner.*

#### Pagsusuri sa Implementasyon ng Python

Gumagamit ang notebook ng isang `InputDispatcher` executor upang ipadala ang parehong kahilingan sa dalawang agent. `WorkflowBuilder` pagkatapos ay ipinapamahagi ang mensaheng iyon sa dalawa at itinatakda ang dalawang agent bilang mga output executor:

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

Tumatanggap nang magkakahiwalay ang dalawang agent ng orihinal na kahilingan. Gumagawa ang planner ng itinerary mula sa kahilingang iyon; hindi nito magagamit ang tugon ng researcher sa graph na ito. I-stream ang mga output event ng workflow upang lagyan ng label ang bawat sagot ayon sa `event.executor_id`nito; maaaring mag-iba ang pagkakasunod-sunod ng pagkumpleto, kaya huwag bigyang-kahulugan ang mga sagot batay sa posisyon ng mga ito.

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

Ipinapasa ng sunud-sunod na graph ang output ng researcher sa planner bago tumakbo ang planner. Tingnan ang [halimbawa ng sunud-sunod na workflow](#case-2-multi-step-sequential-workflow) para sa pattern na ito.

#### .NET (C\#) Pagsusuri sa Implementasyon

Sa .NET, nangangailangan ang pattern na ito ng mas tahasang depinisyon. Ginagawa ang mga custom executor (`ConcurrentStartExecutor` at `ConcurrentAggregationExecutor`) upang pangasiwaan ang lohika ng fan-out at fan-in.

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

Nagdaragdag ang mga conditional workflow ng lohika para sa pagsasanga, kaya maaaring tumahak ang sistema sa iba't ibang landas batay sa mga pansamantalang resulta.

#### Kaligiran ng Sitwasyon

Awtomatikong ginagawa at inilalathala ng workflow na ito ang isang teknikal na tutorial.

1.  **Evangelist-Agent**: Gumagawa ng draft ng tutorial batay sa ibinigay na outline at mga URL.
2.  **ContentReviewer-Agent**: Sinusuri ang draft. Tinitingnan nito kung lampas sa 200 salita ang bilang ng mga salita.
3.  **Conditional Branch**:
      * **Kung Naaprubahan (`Yes`)**: Magpapatuloy ang workflow sa `Publisher-Agent`.
      * **Kung Tinanggihan (`No`)**: Hihinto ang workflow at ilalabas ang dahilan ng pagtanggi.
4.  **Publisher-Agent**: Kung naaprubahan ang draft, ise-save ng agent na ito ang nilalaman sa isang Markdown file.

#### Pagsusuri sa Implementasyon ng Python

Gumagamit ang halimbawang ito ng custom function na `select_targets`upang ipatupad ang lohika ng kondisyon. Ipinapasa ang function na ito sa `add_multi_selection_edge_group` at iniaayon nito ang workflow batay sa field na `review_result` mula sa output ng tagasuri.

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

Ginagamit ang mga custom executor gaya ng `to_reviewer_result` upang suriin ang JSON output ng mga agent at i-convert ito sa mga object na may matibay na uri na masusuri ng selection function.

#### .NET (C\#) Pagsusuri sa Implementasyon

Sa .NET, gumagamit ang drafter ng koneksyong Grounding with Bing Search ng project. Nagiging `ReviewResult`ang structured response ng tagasuri; pinipili ng mga kondisyong typed edge ang Code Interpreter publisher o ang abiso para sa rebisyon.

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

Tanging `Yes` ang umaabot sa `publishExecutor`; `No` na nagpapadala pabalik ng dahilan at draft para rebisahin. Tinatanggihan ng review executor ang anumang iba pang value.

## Konklusyon

Nagbibigay ang Microsoft Agent Framework Workflow ng matatag at nababagong pundasyon para sa pag-aayos ng masalimuot at multi-agent na mga sistema. Sa paggamit ng arkitekturang graph nito at ng mga pangunahing bahagi, makapagdidisenyo at makapagpapatupad ang mga developer ng masalimuot na workflow sa Python at .NET. Nangangailangan man ang iyong application ng simpleng sunud-sunod na pagproseso, sabayang pagpapatupad, o dinamikong lohika ng kondisyon, nag-aalok ang framework ng mga tool para bumuo ng makapangyarihan, nasusukat, at type-safe na mga solusyong pinapagana ng AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->