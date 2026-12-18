# Bygging av applikasjoner med flere agenter ved hjelp av Microsoft Agent Framework Workflow

Denne veiledningen viser deg hvordan du kan forstå og bygge applikasjoner med flere agenter ved hjelp av Microsoft Agent Framework. Vi utforsker de grunnleggende konseptene bak systemer med flere agenter, ser nærmere på arkitekturen til Workflow-komponenten i rammeverket og går gjennom praktiske eksempler i både Python og .NET for ulike arbeidsflytmønstre.

### Forutsetninger for Microsoft Foundry for den betingede arbeidsflyten

Den betingede arbeidsflyten i leksjon 8 krever et Foundry-prosjekt med en distribusjon som støtter Responses API, strukturert utdata og de innebygde verktøyene i eksemplet. Den krever også en betalt ressurs for **Grounding with Bing Search** som er koblet til prosjektet. Den påloggede identiteten må ha rollen **Foundry User** i prosjektet og tillatelse til å bruke Bing-tilkoblingen. Be en prosjektadministrator med rollen **Foundry Project Manager** om å opprette eller endre tilkoblingen. Følg [Kursoppsett](../../../00-course-setup/README.md) for pålogging til Azure og oppsett av tilkoblingen.

## 1\. Forstå systemer med flere agenter

En AI-agent er et system som har flere funksjoner enn en standard stor språkmodell (LLM). Den kan oppfatte omgivelsene sine, ta beslutninger og utføre handlinger for å nå bestemte mål. Et system med flere agenter innebærer at flere slike agenter samarbeider om å løse et problem som ville vært vanskelig eller umulig for én enkelt agent å håndtere alene.

### Vanlige bruksscenarioer

  * **Kompleks problemløsning**: Å dele opp en stor oppgave (f.eks. planlegging av et arrangement for hele selskapet) i mindre deloppgaver som håndteres av spesialiserte agenter (f.eks. en budsjettagent, en logistikkagent og en markedsføringsagent).
  * **Virtuelle assistenter**: En hovedassistent delegerer oppgaver som planlegging, research og bestilling til andre spesialiserte agenter.
  * **Automatisert innholdsproduksjon**: En arbeidsflyt der én agent lager et utkast, en annen kontrollerer nøyaktighet og tone, og en tredje publiserer det.

### Mønstre for flere agenter

Systemer med flere agenter kan organiseres etter flere mønstre som bestemmer hvordan agentene samhandler:

  * **Sekvensielt**: Agentene arbeider i en forhåndsbestemt rekkefølge, som på et samlebånd. Utdataene fra én agent blir inndataene til den neste.
  * **Samtidig**: Agentene arbeider parallelt med ulike deler av en oppgave, og resultatene samles til slutt.
  * **Betinget**: Arbeidsflyten følger ulike baner basert på utdataene fra en agent, omtrent som en if-then-else-setning.

## 2\. Arkitekturen til Microsoft Agent Framework Workflow

Arbeidsflytsystemet i Agent Framework er en avansert orkestreringsmotor som er utviklet for å håndtere komplekse samspill mellom flere agenter. Det bygger på en grafbasert arkitektur som bruker en [kjøringsmodell i Pregel-stil](https://kowshik.github.io/JPregel/pregel_paper.pdf), der behandlingen skjer i synkroniserte trinn kalt «supersteps».

### Kjernekomponenter

Arkitekturen består av tre hoveddeler:

1.  **Eksekutorer**: Dette er de grunnleggende behandlingsenhetene. I eksemplene våre er en `Agent` en type eksekutor. Hver eksekutor kan ha flere meldingsbehandlere som aktiveres automatisk ut fra typen melding som mottas.
2.  **Kanter**: Disse definerer banen meldingene følger mellom eksekutorene. Kanter kan ha betingelser, slik at informasjon kan rutes dynamisk gjennom arbeidsflytgrafen.
3.  **Arbeidsflyt**: Denne komponenten orkestrerer hele prosessen og håndterer eksekutorene, kantene og den overordnede kjøringsflyten. Den sørger for at meldinger behandles i riktig rekkefølge, og strømmer hendelser for observasjon.

*Et diagram som illustrerer kjernekomponentene i arbeidsflytsystemet.*

Denne strukturen gjør det mulig å bygge robuste og skalerbare applikasjoner med grunnleggende mønstre som sekvensielle kjeder, forgrening/og samling for parallell behandling, samt switch-case-logikk for betingede flyter.

## 3\. Praktiske eksempler og kodeanalyse

La oss nå se på hvordan ulike arbeidsflytmønstre kan implementeres ved hjelp av rammeverket. Vi ser på Python- og .NET-kode for hvert eksempel.

### Tilfelle 1: Grunnleggende sekvensiell arbeidsflyt

Dette er det enkleste mønsteret, der utdataene fra én agent sendes direkte videre til en annen. Scenarioet vårt omfatter et hotell `FrontDesk` agent som gir en reiseanbefaling, som deretter vurderes av en `Concierge` agent.

*Diagram over den grunnleggende arbeidsflyten mellom FrontDesk og\> Concierge.*

#### Bakgrunn for scenarioet

En reisende ber om en anbefaling i Paris.

1.  Den `FrontDesk` agenten, som er laget for å være kortfattet, foreslår et besøk på Louvre-museet.
2.  Den `Concierge` agenten, som prioriterer autentiske opplevelser, mottar dette forslaget. Den vurderer anbefalingen og gir tilbakemelding ved å foreslå et mer lokalt og mindre turistpreget alternativ.

#### Analyse av Python-implementeringen

I Python-eksemplet definerer og oppretter vi først de to agentene, hver med spesifikke instruksjoner.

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

Deretter brukes `WorkflowBuilder` til å konstruere grafen. Den `front_desk_agent` starter arbeidsflyten og sender svaret sitt videre til `reviewer_agent`. Svaret fra vurderingsagenten blir utdataene fra arbeidsflyten.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Til slutt kjøres arbeidsflyten med den første brukermeldingen.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Implementeringsanalyse

.NET-implementeringen følger en svært lignende logikk. Først defineres konstanter for agentenes navn og instruksjoner.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-agentene deler en Responses-klient som bruker en modell fra Microsoft Foundry-prosjektet. `WorkflowBuilder` sender anbefalingen fra resepsjonen videre til vurderingsagenten.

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

Deretter kjøres arbeidsflyten med brukerens melding, og resultatene strømmes tilbake.

### Tilfelle 2: Sekvensiell arbeidsflyt med flere trinn

Dette mønsteret utvider den grunnleggende sekvensen med flere agenter. Det egner seg godt for prosesser som krever flere trinn med forbedring eller transformering.

#### Bakgrunn for scenarioet

En bruker ber om et pristilbud på møbler basert på en beskrivelse eller et bilde av en stue.

1.  **Salgsagent**: Identifiserer møblene og lager en liste.
2.  **Prisagent**: Tar listen over møbler og gir en detaljert prisoversikt med budsjett-, mellomklasse- og premiumalternativer.
3.  **Tilbudsagent**: Mottar den prisberegnede listen og formaterer den som et formelt tilbudsdokument i Markdown.

*Diagram over arbeidsflyten mellom Salg og\> Pris og\> tilbud.*

#### Analyse av Python-implementeringen

Tre agenter defineres, hver med en spesialisert rolle. Arbeidsflyten konstrueres ved hjelp av `add_edge` for å opprette en kjede: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Inndataene er en tekstbeskrivelse av rommet. Hver agent sender svaret sitt videre til den neste. Svaret fra tilbudsagenten blir utdataene fra arbeidsflyten.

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

#### .NET (C\#) Implementeringsanalyse

.NET-eksemplet gjenspeiler Python-versjonen. Tre agenter (`salesAgent`, `priceAgent`, `quoteAgent`) opprettes. Funksjonen `WorkflowBuilder` kobler dem sammen sekvensielt.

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

Brukerens melding settes sammen med både bildedataene (som byte) og tekstmeldingen. Metoden `InProcessExecution.RunStreamingAsync` starter arbeidsflyten, og det endelige resultatet hentes fra strømmen.

### Tilfelle 3: Samtidig arbeidsflyt

Dette mønsteret brukes når oppgaver kan utføres samtidig for å spare tid. Det innebærer en «fan-out» til flere agenter og en «fan-in» for å samle resultatene.

#### Bakgrunn for scenarioet

En bruker ber om hjelp til å planlegge en reise til Seattle.

1.  **Distributør (Fan-out)**: Brukerens forespørsel sendes til to agenter samtidig.
2.  **Researcher-agent**: Undersøker attraksjoner, vær og viktige hensyn ved en reise til Seattle i desember.
3.  **Planleggingsagent**: Lager uavhengig av den andre agenten en detaljert reiserute dag for dag.
4.  **Aggregator (Fan-in)**: Resultatene fra både researcheren og planleggeren samles og presenteres sammen som det endelige resultatet.

*Diagram over den samtidige arbeidsflyten med researcher og planlegger.*

#### Analyse av Python-implementeringen

Notatboken bruker en `InputDispatcher` eksekutor til å sende den samme forespørselen til begge agentene. `WorkflowBuilder` videresender deretter meldingen til begge og angir dem som utdataeksekutorer:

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

Begge agentene mottar den opprinnelige forespørselen uavhengig av hverandre. Planleggeren lager en reiserute ut fra forespørselen, men kan ikke bruke svaret fra researcheren i denne grafen. Strøm arbeidsflytens udatahendelser for å merke hvert svar med dets `event.executor_id`; fullføringsrekkefølgen kan variere, så ikke legg betydning i svarenes plassering.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Hvis planleggeren må bruke funnene fra researcheren, bruker du en sekvensiell kant i stedet for fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Den sekvensielle grafen sender utdataene fra researcheren til planleggeren før planleggeren kjører. Se [eksemplet på sekvensiell arbeidsflyt](#case-2-multi-step-sequential-workflow) for dette mønsteret.

#### .NET (C\#) Implementeringsanalyse

I .NET krever dette mønsteret en mer eksplisitt definisjon. Egendefinerte eksekutorer (`ConcurrentStartExecutor` og `ConcurrentAggregationExecutor`) opprettes for å håndtere logikken for fan-out og fan-in.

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

Deretter bruker `WorkflowBuilder` både `AddFanOutEdge` og `AddFanInBarrierEdge` til å konstruere grafen med disse egendefinerte eksekutorene og agentene.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Tilfelle 4: Betinget arbeidsflyt

Betingede arbeidsflyter innfører forgreningslogikk som gjør det mulig for systemet å følge ulike baner basert på mellomresultater.

#### Bakgrunn for scenarioet

Denne arbeidsflyten automatiserer oppretting og publisering av en teknisk veiledning.

1.  **Formidlingsagent**: Skriver et utkast til veiledningen basert på en gitt disposisjon og nettadresser.
2.  **Innholdsvurderingsagent**: Vurderer utkastet og kontrollerer om det inneholder mer enn 200 ord.
3.  **Betinget forgrening**:
      * **Hvis godkjent (`Yes`)**: Arbeidsflyten fortsetter til `Publisher-Agent`.
      * **Hvis avvist (`No`)**: Arbeidsflyten stopper og viser årsaken til avslaget.
4.  **Publiseringsagent**: Hvis utkastet godkjennes, lagrer denne agenten innholdet i en Markdown-fil.

#### Analyse av Python-implementeringen

Dette eksemplet bruker en egendefinert funksjon, `select_targets`, til å implementere den betingede logikken. Denne funksjonen sendes til `add_multi_selection_edge_group` og styrer arbeidsflyten basert på `review_result` -feltet fra vurderingsagentens utdata.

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

Egendefinerte eksekutorer som `to_reviewer_result` brukes til å analysere JSON-utdataene fra agentene og konvertere dem til sterkt typede objekter som utvalgsfunksjonen kan undersøke.

#### .NET (C\#) Implementeringsanalyse

I .NET bruker utkastagenten en Grounding with Bing Search-tilkobling i prosjektet. Vurderingsagentens strukturerte svar blir en `ReviewResult`; typede kantbetingelser velger enten Code Interpreter-publiseringsagenten eller meldingen om at innholdet må revideres.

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

Bare `Yes` fører til at `publishExecutor`; `No` sender årsaken og utkastet tilbake for revidering. Vurderingseksekutoren avviser alle andre verdier.

## Konklusjon

Microsoft Agent Framework Workflow gir et robust og fleksibelt grunnlag for orkestrering av komplekse systemer med flere agenter. Ved å utnytte den grafbaserte arkitekturen og kjernekomponentene kan utviklere utforme og implementere avanserte arbeidsflyter i både Python og .NET. Enten applikasjonen din krever enkel sekvensiell behandling, parallell kjøring eller dynamisk betinget logikk, gir rammeverket deg verktøyene du trenger for å bygge kraftige, skalerbare og typesikre AI-løsninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->