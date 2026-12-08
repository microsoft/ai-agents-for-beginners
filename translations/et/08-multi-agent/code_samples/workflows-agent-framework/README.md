# Mitme agendiga rakenduste loomine Microsoft Agent Framework Workflow abil

See õpetus juhendab teid Microsoft Agent Frameworki abil mitme agendiga rakenduste mõistmisel ja loomisel. Uurime mitme agendiga süsteemide põhimõisteid, süveneme raamistiku Workflow-komponendi arhitektuuri ning vaatame läbi praktilisi näiteid nii Pythonis kui ka .NET-is eri töövoomustrite kohta.

### Microsoft Foundry eeltingimused tingimusliku töövoo jaoks

8. õppetüki tingimuslik töövoog nõuab Foundry projekti ja juurutust, mis toetab Responses API-t, struktureeritud väljundit ning näidise sisseehitatud tööriistu. Samuti on vaja projektiga ühendatud tasulist **Grounding with Bing Search** ressurssi. Sisseloginud identiteedil peab projektis olema roll **Foundry User** ja luba Bingi ühendust kasutada. Paluge **Foundry Project Manageri** rolliga projekti administraatoril ühendus luua või seda muuta. Azure'isse sisselogimise ja ühenduse seadistamise kohta lugege juhendit [Course Setup](../../../00-course-setup/README.md).

## 1\. Mitme agendiga süsteemide mõistmine

Tehisintellekti agent on süsteem, mille võimekus ületab tavalise suure keelemudeli (LLM) oma. See suudab tajuda ümbritsevat keskkonda, otsuseid langetada ja konkreetsete eesmärkide saavutamiseks tegutseda. Mitme agendiga süsteem hõlmab mitme sellise agendi koostööd probleemi lahendamiseks, millega ühel agendil oleks üksi raske või võimatu toime tulla.

### Levinud rakendusstsenaariumid

  * **Keerukate probleemide lahendamine**: Suure ülesande (nt kogu ettevõtet hõlmava ürituse kavandamise) jagamine väiksemateks alamülesanneteks, mida täidavad spetsialiseerunud agendid (nt eelarveagent, logistikaagent ja turundusagent).
  * **Virtuaalsed assistendid**: Peamine assistentagent delegeerib sellised ülesanded nagu ajakava koostamine, uurimistöö ja broneerimine teistele spetsialiseerunud agentidele.
  * **Automatiseeritud sisu loomine**: Töövoog, milles üks agent koostab sisu mustandi, teine kontrollib selle täpsust ja tooni ning kolmas avaldab selle.

### Mitme agendiga mustrid

Mitme agendiga süsteeme saab korraldada mitme mustri järgi, mis määravad nendevahelise suhtluse:

  * **Järjestikune**: Agendid töötavad etteantud järjekorras nagu koosteliinil. Ühe agendi väljundist saab järgmise agendi sisend.
  * **Samaaegne**: Agendid töötavad ülesande eri osadega paralleelselt ja nende tulemused koondatakse lõpus.
  * **Tingimuslik**: Töövoog järgib eri radu olenevalt agendi väljundist, sarnaselt if-then-else-lausele.

## 2\. Microsoft Agent Framework Workflow arhitektuur

Agent Frameworki töövoosüsteem on täiustatud orkestreerimismootor, mis on loodud mitme agendi keerukate vastasmõjude haldamiseks. See põhineb graafiarhitektuuril ja kasutab [Pregeli-laadset täitmismudelit](https://kowshik.github.io/JPregel/pregel_paper.pdf), milles töötlemine toimub sünkroonitud sammudena, mida nimetatakse „ülemsammudeks”.

### Põhikomponendid

Arhitektuur koosneb kolmest põhiosast:

1.  **Täiturid**: Need on põhilised töötlusüksused. Meie näidetes on `Agent` üks täituri tüüp. Igal täituril võib olla mitu sõnumikäsitlejat, mis kutsutakse automaatselt välja vastuvõetud sõnumi tüübi põhjal.
2.  **Servad**: Need määravad sõnumite liikumistee täiturite vahel. Servadel võivad olla tingimused, mis võimaldavad teavet töövoograafis dünaamiliselt suunata.
3.  **Töövoog**: See komponent orkestreerib kogu protsessi, hallates täitureid, servi ja täitmise üldist kulgu. See tagab, et sõnumeid töödeldakse õiges järjekorras, ning saadab jälgitavuse tagamiseks sündmusi.

*Töövoosüsteemi põhikomponentide skeem.*

See struktuur võimaldab luua töökindlaid ja skaleeritavaid rakendusi, kasutades põhimustreid, nagu järjestikused ahelad, paralleelseks töötlemiseks mõeldud hargnemine ja koondamine ning tingimusvoogude jaoks mõeldud switch-case-loogika.

## 3\. Praktilised näited ja koodi analüüs

Vaatame nüüd, kuidas raamistiku abil eri töövoomustreid rakendada. Uurime iga näite puhul nii Pythoni kui ka .NET-i koodi.

### Juhtum 1: Lihtne järjestikune töövoog

See on kõige lihtsam muster, kus ühe agendi väljund edastatakse otse teisele. Meie stsenaariumis annab hotelli `FrontDesk` agent reisisoovituse, mille vaatab seejärel üle `Concierge` agent.

*Lihtsa FrontDesk -\> Concierge töövoo skeem.*

#### Stsenaariumi taust

Reisija küsib Pariisi kohta soovitust.

1.  `FrontDesk` agent, mis on loodud lühidalt vastama, soovitab külastada Louvre'i muuseumi.
2.  `Concierge` agent, kes peab oluliseks autentseid elamusi, saab selle soovituse. Ta vaatab soovituse üle ja annab tagasisidet, pakkudes välja kohalikuma ja vähem turistliku alternatiivi.

#### Pythoni teostuse analüüs

Pythoni näites määratleme ja loome kõigepealt kaks agenti, kummalegi konkreetsed juhised.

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

Järgmisena kasutatakse graafi koostamiseks `WorkflowBuilder`. Alguspunktiks määratakse `front_desk_agent` ning selle väljundi ühendamiseks `reviewer_agent`-ga luuakse serv.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Lõpuks käivitatakse töövoog kasutaja esialgse viibaga.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET-i (C\#) teostuse analüüs

.NET-i teostus järgib väga sarnast loogikat. Kõigepealt määratletakse konstantidena agentide nimed ja juhised.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-i agendid kasutavad ühiselt Microsoft Foundry projektist pärit mudelipõhist Responses-klienti. `WorkflowBuilder` suunab vastuvõtuleti soovituse ülevaatajale.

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

Seejärel käivitatakse töövoog kasutaja sõnumiga ja tulemused voogedastatakse tagasi.

### Juhtum 2: Mitmeastmeline järjestikune töövoog

See muster laiendab lihtsat järjestust, lisades sellesse rohkem agente. See sobib ideaalselt protsessidele, mis nõuavad mitut täpsustamise või teisendamise etappi.

#### Stsenaariumi taust

Kasutaja esitab elutoa pildi ja küsib mööbli hinnapakkumist.

1.  **Sales-Agent**: Tuvastab pildil olevad mööbliesemed ja koostab neist loendi.
2.  **Price-Agent**: Võtab esemete loendi ning esitab üksikasjaliku hinnajaotuse, sealhulgas soodsad, keskmise hinnaklassi ja esmaklassilised valikud.
3.  **Quote-Agent**: Saab hinnastatud loendi ja vormistab selle Markdownis ametlikuks hinnapakkumise dokumendiks.

*Sales -\> Price -\> Quote töövoo skeem.*

#### Pythoni teostuse analüüs

Määratletakse kolm erirolliga agenti. Töövoog koostatakse `add_edge` abil ahelana: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Sisend on `ChatMessage`, mis sisaldab nii teksti kui ka pildi URI-d. Raamistik edastab iga agendi väljundi järjestuses järgmisele agendile, kuni luuakse lõplik hinnapakkumine.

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

#### .NET-i (C\#) teostuse analüüs

.NET-i näide peegeldab Pythoni versiooni. Luuakse kolm agenti (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` seob need järjestikku.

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

Kasutaja sõnum koostatakse nii pildiandmetest (baitidena) kui ka tekstiviibast. Meetod `InProcessExecution.RunStreamingAsync` käivitab töövoo ja lõplik väljund kogutakse voost.

### Juhtum 3: Samaaegne töövoog

Seda mustrit kasutatakse siis, kui ülesandeid saab aja säästmiseks täita samaaegselt. See hõlmab mitmele agendile suunatud „hargnemist” ja tulemuste koondamiseks „koondamist”.

#### Stsenaariumi taust

Kasutaja palub kavandada reisi Seattle'isse.

1.  **Dispetšer (hargnemine)**: Kasutaja päring saadetakse korraga kahele agendile.
2.  **Researcher-Agent**: Uurib Seattle'i vaatamisväärsusi, ilma ja olulisi asjaolusid detsembrikuise reisi jaoks.
3.  **Plan-Agent**: Koostab iseseisvalt üksikasjaliku päevade kaupa reisikava.
4.  **Koondaja (koondamine)**: Nii uurija kui ka planeerija väljundid kogutakse ja esitatakse koos lõpptulemusena.

*Samaaegse Researcher- ja Planner-töövoo skeem.*

#### Pythoni teostuse analüüs

Märkmikus kasutatakse `InputDispatcher` täiturit sama päringu saatmiseks mõlemale agendile. Seejärel suunab `WorkflowBuilder` sõnumi mõlemale agendile ja määrab need väljundtäituriteks:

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

Mõlemad agendid saavad algse päringu eraldi. Planeerija koostab selle päringu põhjal reisikava; selles graafis ei saa ta kasutada uurija vastust. Voogedastage töövoo väljundsündmusi, et märkida iga vastus selle `event.executor_id`-iga; valmimise järjekord võib varieeruda, seega ärge omistage vastuse asukohale erilist tähendust.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Kui planeerija peab kasutama uurija leide, kasutage hargnemise asemel järjestikust serva:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Järjestikune graaf edastab uurija väljundi planeerijale enne, kui planeerija käivitub. Selle mustri kohta vaadake [järjestikuse töövoo näidet](#case-2-multi-step-sequential-workflow).

#### .NET-i (C\#) teostuse analüüs

.NET-is nõuab see muster selgemat määratlust. Hargnemise ja koondamise loogika haldamiseks luuakse kohandatud täiturid (`ConcurrentStartExecutor` ja `ConcurrentAggregationExecutor`).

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

Seejärel kasutab `WorkflowBuilder` graafi koostamiseks kohandatud täitureid ja agente ning meetodeid `AddFanOutEdge` ja `AddFanInBarrierEdge`.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Juhtum 4: Tingimuslik töövoog

Tingimuslikud töövood lisavad hargnemisloogika, mis võimaldab süsteemil vahetulemuste põhjal eri radu valida.

#### Stsenaariumi taust

See töövoog automatiseerib tehnilise õpetuse loomise ja avaldamise.

1.  **Evangelist-Agent**: Kirjutab etteantud struktuuri ja URL-ide põhjal õpetuse mustandi.
2.  **ContentReviewer-Agent**: Vaatab mustandi üle. Kontrollib, kas sõnade arv ületab 200.
3.  **Tingimuslik haru**:
      * **Heakskiidu korral (`Yes`)**: Töövoog jätkub komponendiga `Publisher-Agent`.
      * **Tagasilükkamise korral (`No`)**: Töövoog peatub ja väljastab tagasilükkamise põhjuse.
4.  **Publisher-Agent**: Kui mustand kiidetakse heaks, salvestab see agent sisu Markdown-faili.

#### Pythoni teostuse analüüs

Selles näites kasutatakse tingimusloogika rakendamiseks kohandatud funktsiooni `select_targets`. See funktsioon antakse edasi funktsioonile `add_multi_selection_edge_group` ja suunab töövoogu ülevaataja väljundi välja `review_result` põhjal.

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

Kohandatud täitureid, näiteks `to_reviewer_result`, kasutatakse agentide JSON-väljundi parsimiseks ja selle teisendamiseks tugevalt tüübitud objektideks, mida valikufunktsioon saab uurida.

#### .NET-i (C\#) teostuse analüüs

.NET-is kasutab mustandi koostaja projekti Grounding with Bing Search ühendust. Ülevaataja struktureeritud vastusest saab `ReviewResult`; tüübistatud servatingimused valivad kooditõlgendaja avaldaja või parandusteatise.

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

Ainult `Yes` jõuab täiturini `publishExecutor`; `No` saadab põhjuse ja mustandi parandamiseks tagasi. Ülevaatustäitur lükkab tagasi kõik muud väärtused.

## Kokkuvõte

Microsoft Agent Framework Workflow pakub töökindlat ja paindlikku alust keerukate, mitme agendiga süsteemide orkestreerimiseks. Graafipõhist arhitektuuri ja põhikomponente kasutades saavad arendajad kavandada ja rakendada keerukaid töövooge nii Pythonis kui ka .NET-is. Olenemata sellest, kas teie rakendus vajab lihtsat järjestikust töötlemist, paralleelset täitmist või dünaamilist tingimusloogikat, pakub raamistik tööriistu võimsate, skaleeritavate ja tüübikindlate tehisintellektil põhinevate lahenduste loomiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->