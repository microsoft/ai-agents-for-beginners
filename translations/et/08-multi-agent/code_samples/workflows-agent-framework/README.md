# Mitme agendiga rakenduste loomine Microsoft Agent Framework Workflow abil

See õpetus juhendab teid Microsoft Agent Frameworki abil mitme agendiga rakenduste mõistmisel ja loomisel&#46; Tutvume multiagendisüsteemide põhimõistetega, süveneme raamistiku Workflow&#45;komponendi arhitektuuri ning vaatame praktilisi näiteid eri töövoomustrite kohta nii Pythonis kui ka &#46;NET&#45;is&#46;

### Microsoft Foundry eeltingimused tingimusliku töövoo jaoks

8&#46; õppetunni tingimuslik töövoog nõuab Foundry projekti ja juurutust, mis toetab Responses API&#45;t, struktureeritud väljundit ning näite sisseehitatud tööriistu&#46; Samuti on vaja tasulist **Bing Searchiga maandamist** projektiga ühendatud ressurssi&#46; Sisselogitud identiteedil peab olema projektis **Foundry kasutaja** roll ning õigus Bing&#45;ühendust kasutada&#46; Paluge projekti administraatoril, kellel on **Foundry projektihalduri** roll, ühendus luua või seda muuta&#46; Järgige juhiseid [Kursuse seadistamine](../../../00-course-setup/README.md) Azure&#39;isse sisselogimiseks ja ühenduse seadistamiseks&#46;

## 1\. Multiagendisüsteemide mõistmine

Tehisintellekti agent on süsteem, mille võimalused ulatuvad tavalisest suurest keelemudelist (LLM&#45;ist)kaugemale&#46; See suudab tajuda oma keskkonda, teha otsuseid ja tegutseda konkreetsete eesmärkide saavutamiseks&#46; Multiagendisüsteemis teevad mitu sellist agenti koostööd, et lahendada probleem, millega üks agent üksi toime ei tuleks või mille lahendamine oleks talle keeruline&#46;

### Levinud rakendusstsenaariumid

  * **Keerukate probleemide lahendamine**: Suure ülesande jagamine (nt ettevõtteülese ürituse kavandamine) väiksemateks alamülesanneteks, mida täidavad spetsialiseerunud agendid (nt eelarveagent, logistikaagent ja turundusagent).
  * **Virtuaalsed assistendid**: Peamine assistentagent delegeerib sellised ülesanded nagu ajakava koostamine, uurimistöö ja broneerimine teistele spetsialiseerunud agentidele&#46;
  * **Sisu automaatne loomine**: Töövoog, kus üks agent koostab sisu mustandi, teine kontrollib selle täpsust ja tooni ning kolmas avaldab selle&#46;

### Mitme agendi mustrid

Multiagendisüsteeme saab korraldada mitme mustri järgi, mis määravad, kuidas agendid omavahel suhtlevad&#58;

  * **Järjestikune**: Agendid töötavad etteantud järjekorras nagu koosteliinil&#46; Ühe agendi väljundist saab järgmise agendi sisend&#46;
  * **Samaaegne**: Agendid töötavad ülesande eri osadega paralleelselt ning nende tulemused koondatakse lõpus&#46;
  * **Tingimuslik**: Töövoog liigub eri harudes vastavalt agendi väljundile, sarnaselt if&#45;then&#45;else&#45;lausega&#46;

## 2\. Microsoft Agent Framework Workflow arhitektuur

Agent Frameworki töövoosüsteem on täiustatud orkestreerimismootor, mis on loodud mitme agendi keerukate interaktsioonide haldamiseks&#46; See põhineb graafiarhitektuuril, mis kasutab [Pregeli&#45;laadset täitmismudelit](https://kowshik.github.io/JPregel/pregel_paper.pdf), kus töötlemine toimub sünkroniseeritud sammudena, mida nimetatakse „ülemsammudeks“&#46;

### Põhikomponendid

Arhitektuur koosneb kolmest põhiosast&#58;

1.  **Täiturid**: Need on põhilised töötlemisüksused&#46; Meie näidetes on `Agent` täituri tüüp&#46; Igal täituril võib olla mitu sõnumikäsitlejat, mis käivitatakse automaatselt vastuvõetud sõnumi tüübi põhjal&#46;
2.  **Servad**: Need määravad, millist teed mööda sõnumid täiturite vahel liiguvad&#46; Servadel võivad olla tingimused, mis võimaldavad teavet töövoograafis dünaamiliselt suunata&#46;
3.  **Töövoog**: See komponent orkestreerib kogu protsessi, hallates täitureid, servi ja täitmise üldist kulgu&#46; See tagab sõnumite töötlemise õiges järjekorras ning väljastab jälgitavuse tagamiseks sündmusi&#46;

*Töövoosüsteemi põhikomponente kujutav diagramm.*

See struktuur võimaldab luua töökindlaid ja skaleeritavaid rakendusi, kasutades selliseid põhimustreid nagu järjestikused ahelad, paralleelne hargnemine/ja tulemuste koondamine paralleeltöötluses ning switch&#45;case&#45;loogika tingimuslike voogude jaoks&#46;

## 3\. Praktilised näited ja koodi analüüs

Vaatame nüüd, kuidas raamistiku abil eri töövoomustreid rakendada&#46; Iga näite puhul uurime nii Pythoni kui ka &#46;NET&#45;i koodi&#46;

### Näide 1&#58; lihtne järjestikune töövoog

See on kõige lihtsam muster, kus ühe agendi väljund edastatakse otse teisele&#46; Meie stsenaariumis annab hotelli `FrontDesk` agent reisisoovituse, mille vaatab seejärel üle `Concierge` agent.

*Lihtsa FrontDesk –\> Concierge&#39;i töövoo diagramm.*

#### Stsenaariumi taust

Reisija küsib Pariisi kohta soovitust&#46;

1.  Agent `FrontDesk` pakub lühidusele keskendudes välja Louvre&#39;i muuseumi külastamise&#46;
2.  Agent `Concierge` eelistab autentseid elamusi ja saab selle soovituse&#46; Ta vaatab soovituse üle ning annab tagasisidet, pakkudes välja kohalikuma ja vähem turistliku alternatiivi&#46;

#### Pythoni teostuse analüüs

Pythoni näites määratleme ja loome kõigepealt kaks agenti, kummalegi konkreetsed juhised&#46;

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

Seejärel kasutatakse `WorkflowBuilder` graafi koostamiseks&#46; `front_desk_agent` käivitab töövoo ja edastab oma vastuse `reviewer_agent`le&#46; Ülevaataja vastus on töövoo väljund&#46;

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Lõpuks käivitatakse töövoog kasutaja algse viibaga&#46;

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) teostuse analüüs

&#46;NET&#45;i teostus järgib väga sarnast loogikat&#46; Kõigepealt määratletakse agentide nimede ja juhiste konstandid&#46;

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

&#46;NET&#45;i agendid kasutavad Microsoft Foundry projektist pärinevat mudeliga ühendatud Responses&#45;klienti&#46; `WorkflowBuilder` suunab vastuvõtulaua soovituse ülevaatajale&#46;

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

Seejärel käivitatakse töövoog kasutaja sõnumiga ning tulemused edastatakse voona tagasi&#46;

### Näide 2&#58; mitmeastmeline järjestikune töövoog

See muster laiendab lihtsat järjestust, lisades sellesse rohkem agente&#46; See sobib ideaalselt protsessidele, mis nõuavad mitut täiustamise või teisendamise etappi&#46;

#### Stsenaariumi taust

Kasutaja küsib elutoa kirjelduse või pildi põhjal mööblipakkumist&#46;

1.  **Müügiagent**: Tuvastab mööbliesemed ja koostab loendi&#46;
2.  **Hinnaagent**: Võtab esemete loendi ning esitab üksikasjaliku hinnajaotuse, mis sisaldab soodsaid, keskmise hinnaklassi ja esmaklassilisi valikuid&#46;
3.  **Pakkumise agent**: Saab hinnastatud loendi ja vormistab selle Markdown&#45;vormingus ametlikuks pakkumisdokumendiks&#46;

*Müügi –\> hinna –\> pakkumise töövoo diagramm.*

#### Pythoni teostuse analüüs

Määratletakse kolm eri rolliga agenti&#46; Töövoog koostatakse, kasutades `add_edge` ahela loomiseks&#58; `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Sisendiks on ruumi tekstiline kirjeldus&#46; Iga agent edastab oma vastuse järgmisele agendile&#46; Pakkumisagendi vastus on töövoo väljund&#46;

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

#### .NET (C\#) teostuse analüüs

&#46;NET&#45;i näide järgib Pythoni versiooni&#46; Luuakse kolm agenti (`salesAgent`, `priceAgent`, `quoteAgent`) &#46; `WorkflowBuilder` ühendab need järjestikku&#46;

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

Kasutaja sõnum koostatakse nii pildiandmete (baitidena) kui ka tekstiviiba põhjal&#46; Meetod `InProcessExecution.RunStreamingAsync` käivitab töövoo ning lõplik väljund saadakse voost&#46;

### Näide 3&#58; samaaegne töövoog

Seda mustrit kasutatakse siis, kui ülesandeid saab aja säästmiseks täita samaaegselt&#46; Mitu agenti saavad sisendi paralleelselt ning nende tulemused koondatakse&#46;

#### Stsenaariumi taust

Kasutaja palub kavandada reisi Seattle&#39;isse&#46;

1.  **Suunaagent (Paralleelne hargnemine)**: Kasutaja päring saadetakse korraga kahele agendile&#46;
2.  **Uurimisagent**: Uurib Seattle&#39;i detsembrikuu reisi jaoks vaatamisväärsusi, ilmaolusid ja olulisi asjaolusid&#46;
3.  **Planeerimisagent**: Koostab iseseisvalt üksikasjaliku päevade kaupa reisikava&#46;
4.  **Koondaja (Tulemuste koondamine)**: Nii uurija kui ka planeerija väljundid kogutakse kokku ja esitatakse koos lõpptulemusena&#46;

*Uurija ja planeerija samaaegse töövoo diagramm.*

#### Pythoni teostuse analüüs

Märkmik kasutab `InputDispatcher` täiturit, et saata sama päring mõlemale agendile&#46; `WorkflowBuilder` seejärel saadab selle sõnumi paralleelselt edasi ja määrab mõlemad agendid väljundtäituriteks&#58;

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

Mõlemad agendid saavad algse päringu iseseisvalt&#46; Planeerija koostab selle põhjal reisikava; selles graafis ei saa ta kasutada uurija vastust&#46; Märgista iga vastus töövoo väljundsündmuste voogedastamisel selle `event.executor_id`ga; valmimise järjekord võib varieeruda, seega ära omista vastusele tähendust selle asukoha põhjal&#46;

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Kui planeerija peab kasutama uurija leide, kasuta paralleelse hargnemise asemel järjestikust serva&#58;

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Järjestikuses graafis edastatakse uurija väljund planeerijale enne planeerija käivitamist&#46; Vaata mustri kohta [järjestikuse töövoo näidet](#case-2-multi-step-sequential-workflow) &#46;

#### .NET (C\#) teostuse analüüs

&#46;NET&#45;is nõuab see muster selgemat määratlust&#46; Luuakse kohandatud täiturid (`ConcurrentStartExecutor` ja `ConcurrentAggregationExecutor`) hargnemise ning tulemuste koondamise loogika haldamiseks&#46;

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

Seejärel kasutab `WorkflowBuilder` ning `AddFanOutEdge` ja `AddFanInBarrierEdge` graafi koostamiseks nende kohandatud täiturite ja agentidega&#46;

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Näide 4&#58; tingimuslik töövoog

Tingimuslikud töövood lisavad hargnemisloogika, mis võimaldab süsteemil vahetulemuste põhjal eri teid valida&#46;

#### Stsenaariumi taust

See töövoog automatiseerib tehnilise õpetuse loomise ja avaldamise&#46;

1.  **Tehnikaevangelisti agent**: Kirjutab antud kava ja URL&#45;ide põhjal õpetuse mustandi&#46;
2.  **Sisutoimetaja agent**: Vaatab mustandi üle&#46; Kontrollib, kas selle sõnade arv ületab 200 sõna&#46;
3.  **Tingimuslik haru**:
      * **Kui kiidetakse heaks (`Yes`)**: Töövoog jätkub jaotisse `Publisher-Agent`.
      * **Kui lükatakse tagasi (`No`)**: Töövoog peatub ja väljastab tagasilükkamise põhjuse&#46;
4.  **Avaldamisagent**: Kui mustand kiidetakse heaks, salvestab see agent sisu Markdown&#45;faili&#46;

#### Pythoni teostuse analüüs

Selles näites kasutatakse kohandatud funktsiooni `select_targets`tingimusloogika rakendamiseks&#46; See funktsioon edastatakse `add_multi_selection_edge_group` ning suunab töövoogu vastavalt `review_result` väljale ülevaataja väljundis&#46;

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

Kohandatud täiturid, nagu `to_reviewer_result` kasutatakse agentide JSON&#45;väljundi parsimiseks ja selle teisendamiseks tüübikindlateks objektideks, mida valikufunktsioon saab kontrollida&#46;

#### .NET (C\#) teostuse analüüs

&#46;NET&#45;is kasutab mustandi koostaja projekti Grounding with Bing Search ühendust&#46; Ülevaataja struktureeritud vastusest saab `ReviewResult`; tüübistatud servatingimused valivad kooditõlgendaja abil avaldaja või muudatusteate&#46;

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

Ainult `Yes` jõuab `publishExecutor`; `No` saadab põhjuse ja mustandi muutmiseks tagasi&#46; Ülevaatustäitur lükkab tagasi kõik muud väärtused&#46;

## Kokkuvõte

Microsoft Agent Framework Workflow pakub tugevat ja paindlikku alust keerukate multiagendisüsteemide orkestreerimiseks&#46; Selle graafipõhise arhitektuuri ja põhikomponentide abil saavad arendajad kujundada ja rakendada keerukaid töövooge nii Pythonis kui ka &#46;NET&#45;is&#46; Olenemata sellest, kas teie rakendus vajab lihtsat järjestikust töötlemist, paralleelset täitmist või dünaamilist tingimusloogikat, pakub raamistik tööriistu võimsate, skaleeritavate ja tüübikindlate tehisintellektil põhinevate lahenduste loomiseks&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->