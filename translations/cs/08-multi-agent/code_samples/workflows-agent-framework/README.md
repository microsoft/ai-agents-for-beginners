# Tvorba aplikací s více agenty pomocí Microsoft Agent Framework Workflow

Tento návod vás provede porozuměním aplikacím s více agenty a jejich tvorbou pomocí Microsoft Agent Framework. Prozkoumáme základní koncepty systémů s více agenty, podíváme se na architekturu komponenty Workflow tohoto frameworku a projdeme si praktické příklady různých vzorů pracovních postupů v Pythonu i .NET.

### Předpoklady Microsoft Foundry pro podmíněný pracovní postup

Podmíněný pracovní postup v lekci 8 vyžaduje projekt Foundry s nasazením podporujícím Responses API, strukturovaný výstup a integrované nástroje ukázky. Vyžaduje také placený prostředek **Grounding with Bing Search** připojený k projektu. Přihlášená identita musí mít roli **Foundry User** v projektu a oprávnění používat připojení Bing. Požádejte správce projektu s rolí **Foundry Project Manager** o vytvoření nebo změnu připojení. Pokyny k přihlášení k Azure a nastavení připojení najdete v části [Nastavení kurzu](../../../00-course-setup/README.md) .

## 1\. Porozumění systémům s více agenty

Agent AI je systém, který překonává možnosti běžného velkého jazykového modelu (LLM). Dokáže vnímat své prostředí, rozhodovat se a podnikat kroky k dosažení konkrétních cílů. Systém s více agenty tvoří několik takových agentů, kteří spolupracují na řešení problému, s nímž by si jeden agent sám poradil jen obtížně, nebo vůbec.

### Běžné scénáře použití

  * **Řešení složitých problémů**: Rozdělení rozsáhlého úkolu (například plánování firemní akce) na menší dílčí úkoly, které řeší specializovaní agenti (například agent pro rozpočet, agent pro logistiku a agent pro marketing).
  * **Virtuální asistenti**: Hlavní asistent deleguje úkoly, jako je plánování, vyhledávání informací a rezervace, na další specializované agenty.
  * **Automatizovaná tvorba obsahu**: Pracovní postup, v němž jeden agent vytvoří návrh obsahu, druhý zkontroluje jeho přesnost a tón a třetí jej zveřejní.

### Vzory systémů s více agenty

Systémy s více agenty lze uspořádat podle několika vzorů, které určují, jak spolu agenti komunikují:

  * **Sekvenční**: Agenti pracují v předem určeném pořadí, podobně jako na montážní lince. Výstup jednoho agenta se stává vstupem dalšího.
  * **Souběžný**: Agenti pracují paralelně na různých částech úkolu a jejich výsledky se na konci sloučí.
  * **Podmíněný**: Pracovní postup pokračuje různými cestami podle výstupu agenta, podobně jako příkaz if-then-else.

## 2\. Architektura Microsoft Agent Framework Workflow

Systém pracovních postupů Agent Framework je pokročilý orchestrátor určený ke správě složitých interakcí mezi více agenty. Je založen na architektuře orientované na graf, která používá model provádění ve stylu [Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), v němž zpracování probíhá v synchronizovaných krocích zvaných „superkroky“.

### Základní komponenty

Architektura se skládá ze tří hlavních částí:

1.  **Executory**: Jde o základní jednotky zpracování. V našich příkladech je `Agent` typem executoru. Každý executor může mít několik obslužných rutin zpráv, které se automaticky zavolají podle typu přijaté zprávy.
2.  **Hrany**: Určují cestu, kterou zprávy putují mezi executory. Hrany mohou mít podmínky, které umožňují dynamicky směrovat informace grafem pracovního postupu.
3.  **Workflow**: Tato komponenta orchestruje celý proces, spravuje executory, hrany i celkový průběh provádění. Zajišťuje správné pořadí zpracování zpráv a streamuje události pro účely pozorovatelnosti.

*Diagram znázorňující základní komponenty systému pracovních postupů.*

Tato struktura umožňuje vytvářet robustní a škálovatelné aplikace pomocí základních vzorů, jako jsou sekvenční řetězce, rozdělení/a opětovné sloučení pro paralelní zpracování a logika switch-case pro podmíněné větvení.

## 3\. Praktické příklady a analýza kódu

Nyní se podíváme, jak pomocí tohoto frameworku implementovat různé vzory pracovních postupů. U každého příkladu si prohlédneme kód v Pythonu i .NET.

### Případ 1: Základní sekvenční pracovní postup

Jde o nejjednodušší vzor, v němž se výstup jednoho agenta předává přímo dalšímu. V našem scénáři hotelový `FrontDesk` agent navrhne cestu a jeho doporučení následně zkontroluje `Concierge` agent.

*Diagram základního pracovního postupu recepce –\> concierge.*

#### Popis scénáře

Cestovatel požádá o doporučení v Paříži.

1.  Agent `FrontDesk` navrhne návštěvu muzea Louvre; jeho úkolem je stručnost.
2.  Agent `Concierge` upřednostňuje autentické zážitky a toto doporučení obdrží. Zkontroluje ho a poskytne zpětnou vazbu s návrhem místnější, méně turistické alternativy.

#### Analýza implementace v Pythonu

V příkladu v Pythonu nejprve definujeme a vytvoříme oba agenty, každého s konkrétními pokyny.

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

Poté se k sestavení grafu použije `WorkflowBuilder` . `front_desk_agent` spustí pracovní postup a předá svou odpověď `reviewer_agent`. Odpověď recenzenta je výstupem pracovního postupu.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Nakonec se pracovní postup spustí s počátečním požadavkem uživatele.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analýza implementace

Implementace v .NET používá velmi podobnou logiku. Nejprve se definují konstanty pro názvy agentů a jejich pokyny.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenti v .NET sdílejí klienta Responses napojeného na model z projektu Microsoft Foundry. `WorkflowBuilder` směruje doporučení recepce recenzentovi.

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

Poté se pracovní postup spustí se zprávou uživatele a výsledky se streamují zpět.

### Případ 2: Vícekrokový sekvenční pracovní postup

Tento vzor rozšiřuje základní posloupnost o další agenty. Hodí se pro procesy, které vyžadují několik fází úprav nebo transformace.

#### Popis scénáře

Uživatel požádá o cenovou nabídku na nábytek na základě popisu nebo obrázku obývacího pokoje.

1.  **Agent pro prodej**: Určí jednotlivé kusy nábytku a sestaví jejich seznam.
2.  **Agent pro ceny**: Vezme seznam položek a připraví podrobný rozpis cen včetně levných, středně drahých a prémiových variant.
3.  **Agent pro nabídky**: Převezme oceněný seznam a naformátuje jej jako oficiální cenovou nabídku v Markdownu.

*Diagram pracovního postupu prodej –\> ceny –\> nabídka.*

#### Analýza implementace v Pythonu

Definují se tři agenti, každý se specializovanou úlohou. Pracovní postup se sestaví pomocí `add_edge` a vytvoří se řetězec: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Vstupem je textový popis místnosti. Každý agent předá svou odpověď dalšímu. Odpověď agenta pro nabídky je výstupem pracovního postupu.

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

#### .NET (C\#) Analýza implementace

Příklad v .NET odpovídá verzi v Pythonu. Vytvoří se tři agenti (`salesAgent`, `priceAgent`, `quoteAgent`) . Jejich propojení v sekvenčním pořadí zajišťuje `WorkflowBuilder` .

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

Zpráva uživatele se sestaví z obrazových dat (ve formě bajtů) i textového zadání. Metoda `InProcessExecution.RunStreamingAsync` spustí pracovní postup a z výstupního streamu se zachytí konečný výsledek.

### Případ 3: Souběžný pracovní postup

Tento vzor se používá, když lze úkoly provádět současně a ušetřit tak čas. Zahrnuje rozeslání požadavku více agentům a sloučení výsledků.

#### Popis scénáře

Uživatel požádá o naplánování výletu do Seattlu.

1.  **Dispečer (Rozeslání)**: Požadavek uživatele se odešle dvěma agentům současně.
2.  **Agent výzkumník**: Zjišťuje informace o zajímavostech, počasí a důležitých okolnostech cesty do Seattlu v prosinci.
3.  **Agent plánovač**: Nezávisle připraví podrobný itinerář cesty na každý den.
4.  **Agregátor (Sloučení)**: Výstupy výzkumníka i plánovače se shromáždí a společně předloží jako konečný výsledek.

*Diagram souběžného pracovního postupu výzkumníka a plánovače.*

#### Analýza implementace v Pythonu

Zápisník používá `InputDispatcher` executor k odeslání stejného požadavku oběma agentům. `WorkflowBuilder` poté tuto zprávu rozešle a oba agenty určí jako výstupní executory:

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

Oba agenti obdrží původní požadavek nezávisle na sobě. Plánovač na jeho základě vytvoří itinerář; v tomto grafu nemůže využít odpověď výzkumníka. Streamujte výstupní události pracovního postupu a označte každou odpověď podle jejího `event.executor_id`; pořadí dokončení se může lišit, proto nepřisuzujte význam pořadí odpovědí.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Pokud má plánovač využít zjištění výzkumníka, použijte místo rozesílání sekvenční hranu:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sekvenční graf předá výstup výzkumníka plánovači, než plánovač začne pracovat. Vzor najdete v [příkladu sekvenčního pracovního postupu](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) Analýza implementace

V .NET vyžaduje tento vzor explicitnější definici. Vytvoří se vlastní executory (`ConcurrentStartExecutor` a `ConcurrentAggregationExecutor`) pro zpracování logiky rozeslání a sloučení.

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

Poté `WorkflowBuilder` použije `AddFanOutEdge` a `AddFanInBarrierEdge` k sestavení grafu s těmito vlastními executory a agenty.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Případ 4: Podmíněný pracovní postup

Podmíněné pracovní postupy zavádějí logiku větvení, která systému umožňuje volit různé cesty podle průběžných výsledků.

#### Popis scénáře

Tento pracovní postup automatizuje tvorbu a zveřejnění technického návodu.

1.  **Agent propagátor**: Napíše návrh návodu na základě zadané osnovy a adres URL.
2.  **Agent pro kontrolu obsahu**: Zkontroluje návrh a ověří, zda má více než 200 slov.
3.  **Podmíněná větev**:
      * **Pokud je schválen (`Yes`)**: Pracovní postup pokračuje k `Publisher-Agent`.
      * **Pokud je zamítnut (`No`)**: Pracovní postup se zastaví a zobrazí důvod zamítnutí.
4.  **Agent vydavatel**: Pokud je návrh schválen, tento agent uloží obsah do souboru Markdown.

#### Analýza implementace v Pythonu

Tento příklad používá vlastní funkci `select_targets`k implementaci podmíněné logiky. Tato funkce se předá `add_multi_selection_edge_group` a podle pole `review_result` ve výstupu recenzenta nasměruje pracovní postup.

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

Vlastní executory, například `to_reviewer_result` slouží k parsování výstupu agentů ve formátu JSON a k jeho převodu na silně typované objekty, které může výběrová funkce zkontrolovat.

#### .NET (C\#) Analýza implementace

V .NET používá tvůrce návrhu připojení projektu Grounding with Bing Search. Strukturovaná odpověď recenzenta se stane `ReviewResult`; typované podmínky hran vyberou vydavatele Code Interpreter, nebo oznámení o nutnosti úprav.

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

Pouze `Yes` dosáhne `publishExecutor`; `No` odešle důvod a návrh zpět k úpravě. Executor pro kontrolu odmítne jakoukoli jinou hodnotu.

## Závěr

Microsoft Agent Framework Workflow představuje robustní a flexibilní základ pro orchestraci složitých systémů s více agenty. Díky architektuře založené na grafech a základním komponentám mohou vývojáři navrhovat a implementovat sofistikované pracovní postupy v Pythonu i .NET. Ať už vaše aplikace vyžaduje jednoduché sekvenční zpracování, paralelní provádění nebo dynamickou podmíněnou logiku, tento framework nabízí nástroje k vytváření výkonných, škálovatelných a typově bezpečných řešení využívajících umělou inteligenci.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->