# Bygging av applikasjoner med flere agenter ved hjelp av Microsoft Agent Framework Workflow

Denne veiledningen hjelper deg med å forstå og bygge applikasjoner med flere agenter ved hjelp av Microsoft Agent Framework. Vi utforsker kjernebegrepene i systemer med flere agenter, ser nærmere på arkitekturen til Workflow-komponenten i rammeverket og går gjennom praktiske eksempler i både Python og .NET for ulike arbeidsflytmønstre.

### Forutsetninger for Microsoft Foundry for den betingede arbeidsflyten

Den betingede arbeidsflyten i leksjon 8 krever et Foundry-prosjekt med en distribusjon som støtter Responses API, strukturert utdata og de innebygde verktøyene i eksemplet. Den krever også en betalt **Grounding with Bing Search**-ressurs som er koblet til prosjektet. Den påloggede identiteten må ha **Foundry User** på prosjektet og tillatelse til å bruke Bing-tilkoblingen. Be en prosjektadministrator med rollen **Foundry Project Manager** om å opprette eller endre tilkoblingen. Følg [Kursoppsett](../../../00-course-setup/README.md) for å konfigurere Azure-pålogging og tilkoblingen.

## 1\. Forstå systemer med flere agenter

En AI-agent er et system som går utover funksjonene til en vanlig stor språkmodell (LLM). Den kan oppfatte omgivelsene sine, ta beslutninger og utføre handlinger for å nå bestemte mål. Et system med flere agenter omfatter flere slike agenter som samarbeider om å løse et problem som det ville være vanskelig eller umulig for én enkelt agent å håndtere alene.

### Vanlige bruksscenarioer

  * **Løsning av komplekse problemer**: Dele opp en stor oppgave (f.eks. planlegging av et bedriftsarrangement) i mindre deloppgaver som håndteres av spesialiserte agenter (f.eks. en budsjettagent, en logistikkagent og en markedsføringsagent).
  * **Virtuelle assistenter**: En hovedassistentagent delegerer oppgaver som planlegging, research og bestilling til andre spesialiserte agenter.
  * **Automatisert innholdsproduksjon**: En arbeidsflyt der én agent utarbeider innhold, en annen kontrollerer nøyaktighet og tone, og en tredje publiserer det.

### Mønstre for flere agenter

Systemer med flere agenter kan organiseres etter flere mønstre, som bestemmer hvordan agentene samhandler:

  * **Sekvensielt**: Agentene arbeider i en forhåndsdefinert rekkefølge, som på et samlebånd. Utdataene fra én agent blir inndataene til den neste.
  * **Samtidig**: Agentene arbeider parallelt med ulike deler av en oppgave, og resultatene samles til slutt.
  * **Betinget**: Arbeidsflyten følger ulike baner basert på utdataene fra en agent, på samme måte som en if-then-else-setning.

## 2\. Arkitekturen til Microsoft Agent Framework Workflow

Arbeidsflytsystemet i Agent Framework er en avansert orkestreringsmotor som er utviklet for å håndtere komplekse samhandlinger mellom flere agenter. Det bygger på en grafbasert arkitektur som bruker en [Pregel-lignende kjøremodell](https://kowshik.github.io/JPregel/pregel_paper.pdf), der behandlingen skjer i synkroniserte trinn kalt «supertrinn».

### Kjernekomponenter

Arkitekturen består av tre hoveddeler:

1.  **Eksekutører**: Dette er de grunnleggende behandlingsenhetene. I eksemplene våre er en `Agent` en type eksekutør. Hver eksekutør kan ha flere meldingsbehandlere som automatisk aktiveres basert på typen melding som mottas.
2.  **Kanter**: Disse definerer banen meldingene følger mellom eksekutører. Kanter kan ha betingelser som gjør det mulig å rute informasjon dynamisk gjennom arbeidsflytgrafen.
3.  **Arbeidsflyt**: Denne komponenten orkestrerer hele prosessen og håndterer eksekutørene, kantene og den overordnede kjøringsflyten. Den sørger for at meldinger behandles i riktig rekkefølge, og strømmer hendelser slik at det er mulig å observere prosessen.

*Et diagram som illustrerer kjernekomponentene i arbeidsflytsystemet.*

Denne strukturen gjør det mulig å bygge robuste og skalerbare applikasjoner ved hjelp av grunnleggende mønstre som sekvensielle kjeder, fan-out/fan-in for parallell behandling og switch-case-logikk for betingede flyter.

## 3\. Praktiske eksempler og kodeanalyse

La oss nå se på hvordan vi kan implementere ulike arbeidsflytmønstre ved hjelp av rammeverket. Vi ser på Python- og .NET-kode for hvert eksempel.

### Eksempel 1: Grunnleggende sekvensiell arbeidsflyt

Dette er det enkleste mønsteret, der utdataene fra én agent sendes direkte videre til en annen. I scenarioet vårt gir en hotellagent for `FrontDesk` en reiseanbefaling, som deretter vurderes av en `Concierge`-agent.

*Diagram over den grunnleggende FrontDesk -\> Concierge-arbeidsflyten.*

#### Bakgrunn for scenarioet

En reisende ber om en anbefaling i Paris.

1.  `FrontDesk`-agenten, som er laget for å være kortfattet, foreslår et besøk på Louvre-museet.
2.  `Concierge`-agenten, som prioriterer autentiske opplevelser, mottar dette forslaget. Den vurderer anbefalingen og gir tilbakemelding med et forslag til et mer lokalt og mindre turistpreget alternativ.

#### Analyse av Python-implementasjonen

I Python-eksemplet definerer og oppretter vi først de to agentene, hver med sine egne instruksjoner.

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

Deretter brukes `WorkflowBuilder` til å konstruere grafen. `front_desk_agent` angis som startpunkt, og det opprettes en kant som kobler utdataene derfra til `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

#### Analyse av .NET-implementasjonen (C\#)

.NET-implementasjonen følger svært lik logikk. Først defineres konstanter for agentenes navn og instruksjoner.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-agentene deler en Responses-klient med modelltilknytning fra Microsoft Foundry-prosjektet. `WorkflowBuilder` ruter anbefalingen fra resepsjonen til vurderingsagenten.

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

### Eksempel 2: Sekvensiell arbeidsflyt med flere trinn

Dette mønsteret utvider den grunnleggende sekvensen med flere agenter. Det passer godt for prosesser som krever flere trinn med forbedring eller transformasjon.

#### Bakgrunn for scenarioet

En bruker sender inn et bilde av en stue og ber om et pristilbud på møbler.

1.  **Sales-Agent**: Identifiserer møblene på bildet og lager en liste.
2.  **Price-Agent**: Bruker listen over møbler og gir en detaljert prisoversikt med rimelige, mellomklasse- og premiumalternativer.
3.  **Quote-Agent**: Mottar den prisberegnede listen og formaterer den som et formelt tilbudsdokument i Markdown.

*Diagram over Sales -\> Price -\> Quote-arbeidsflyten.*

#### Analyse av Python-implementasjonen

Tre agenter defineres, hver med en spesialisert rolle. Arbeidsflyten konstrueres ved hjelp av `add_edge` for å opprette en kjede: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Inndataene er en `ChatMessage` som inneholder både tekst og bildets URI. Rammeverket sørger for at utdataene fra hver agent sendes videre til den neste i sekvensen, helt til det endelige tilbudet er generert.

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

#### Analyse av .NET-implementasjonen (C\#)

.NET-eksemplet gjenspeiler Python-versjonen. Tre agenter (`salesAgent`, `priceAgent`, `quoteAgent`) opprettes. `WorkflowBuilder` kobler dem sammen i sekvens.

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

Brukermeldingen konstrueres med både bildedataene (som byte) og tekstmeldingen. Metoden `InProcessExecution.RunStreamingAsync` starter arbeidsflyten, og de endelige utdataene hentes fra strømmen.

### Eksempel 3: Samtidig arbeidsflyt

Dette mønsteret brukes når oppgaver kan utføres samtidig for å spare tid. Det innebærer fan-out til flere agenter og fan-in for å samle resultatene.

#### Bakgrunn for scenarioet

En bruker ber om hjelp til å planlegge en tur til Seattle.

1.  **Distributør (Fan-Out)**: Brukerens forespørsel sendes til to agenter samtidig.
2.  **Researcher-Agent**: Undersøker attraksjoner, vær og viktige hensyn for en tur til Seattle i desember.
3.  **Plan-Agent**: Lager uavhengig av dette en detaljert reiserute dag for dag.
4.  **Aggregator (Fan-In)**: Utdataene fra både researcheren og planleggeren samles inn og presenteres sammen som det endelige resultatet.

*Diagram over den samtidige arbeidsflyten med Researcher og Planner.*

#### Analyse av Python-implementasjonen

Notatblokken bruker en `InputDispatcher`-eksekutør til å sende den samme forespørselen til begge agentene. `WorkflowBuilder` sender deretter meldingen til begge og angir begge agentene som utdataeksekutører:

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

Begge agentene mottar den opprinnelige forespørselen uavhengig av hverandre. Planleggeren lager en reiserute basert på forespørselen; den kan ikke bruke svaret fra researcheren i denne grafen. Strøm arbeidsflytens utdatahendelser for å merke hvert svar med dets `event.executor_id`; rekkefølgen på fullføringen kan variere, så ikke legg mening i svarenes plassering.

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

#### Analyse av .NET-implementasjonen (C\#)

I .NET krever dette mønsteret en mer eksplisitt definisjon. Det opprettes egendefinerte eksekutører (`ConcurrentStartExecutor` og `ConcurrentAggregationExecutor`) for å håndtere fan-out- og fan-in-logikken.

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

`WorkflowBuilder` bruker deretter `AddFanOutEdge` og `AddFanInBarrierEdge` til å konstruere grafen med disse egendefinerte eksekutørene og agentene.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Eksempel 4: Betinget arbeidsflyt

Betingede arbeidsflyter introduserer forgreningslogikk, slik at systemet kan følge ulike baner basert på mellomresultater.

#### Bakgrunn for scenarioet

Denne arbeidsflyten automatiserer oppretting og publisering av en teknisk veiledning.

1.  **Evangelist-Agent**: Skriver et utkast til veiledningen basert på en gitt disposisjon og URL-er.
2.  **ContentReviewer-Agent**: Vurderer utkastet. Den kontrollerer om ordantallet er over 200 ord.
3.  **Betinget forgrening**:
      * **Hvis godkjent (`Yes`)**: Arbeidsflyten fortsetter til `Publisher-Agent`.
      * **Hvis avvist (`No`)**: Arbeidsflyten stopper og sender ut årsaken til avvisningen.
4.  **Publisher-Agent**: Hvis utkastet godkjennes, lagrer denne agenten innholdet i en Markdown-fil.

#### Analyse av Python-implementasjonen

Dette eksemplet bruker en egendefinert funksjon, `select_targets`, til å implementere den betingede logikken. Funksjonen sendes til `add_multi_selection_edge_group` og styrer arbeidsflyten basert på `review_result`-feltet fra vurderingsagentens utdata.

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

Egendefinerte eksekutører som `to_reviewer_result` brukes til å analysere JSON-utdataene fra agentene og konvertere dem til sterkt typede objekter som utvalgsfunksjonen kan undersøke.

#### Analyse av .NET-implementasjonen (C\#)

I .NET bruker utkastforfatteren en Grounding with Bing Search-tilkobling i prosjektet. Vurderingsagentens strukturerte svar blir til en `ReviewResult`; typede kantbetingelser velger enten Code Interpreter-publiseringsagenten eller meldingen om at innholdet må revideres.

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

Bare `Yes` går videre til `publishExecutor`; `No` sender årsaken og utkastet tilbake for revidering. Vurderingseksekutøren avviser alle andre verdier.

## Konklusjon

Microsoft Agent Framework Workflow gir et robust og fleksibelt grunnlag for å orkestrere komplekse systemer med flere agenter. Ved å utnytte den grafbaserte arkitekturen og kjernekomponentene kan utviklere utforme og implementere avanserte arbeidsflyter i både Python og .NET. Enten applikasjonen krever enkel sekvensiell behandling, parallell kjøring eller dynamisk betinget logikk, tilbyr rammeverket verktøyene som trengs for å bygge kraftige, skalerbare og typesikre KI-løsninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->