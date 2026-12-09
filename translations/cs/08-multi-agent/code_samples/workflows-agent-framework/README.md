# Vytváření aplikací s více agenty pomocí Microsoft Agent Framework Workflow

Tento kurz vás provede porozuměním aplikacím s více agenty a jejich vytvářením pomocí Microsoft Agent Framework. Prozkoumáme základní koncepty systémů s více agenty, podíváme se na architekturu komponenty Workflow tohoto frameworku a projdeme si praktické příklady různých vzorů pracovních postupů v Pythonu i .NET.

### Požadavky Microsoft Foundry pro podmíněný pracovní postup

Podmíněný pracovní postup z lekce 8 vyžaduje projekt Foundry s nasazením, které podporuje Responses API, strukturovaný výstup a integrované nástroje ukázky. Vyžaduje také placený prostředek **Grounding with Bing Search** připojený k projektu. Přihlášená identita potřebuje roli **Foundry User** v projektu a oprávnění používat připojení Bing. Požádejte správce projektu s rolí **Foundry Project Manager** o vytvoření nebo změnu připojení. Postup přihlášení k Azure a nastavení připojení najdete v části [Nastavení kurzu](../../../00-course-setup/README.md) .

## 1\. Porozumění systémům s více agenty

Agent AI je systém, který přesahuje možnosti běžného velkého jazykového modelu (LLM). Dokáže vnímat své prostředí, rozhodovat se a podnikat kroky k dosažení konkrétních cílů. Systém s více agenty zahrnuje několik takových agentů, kteří spolupracují na řešení problému, s nímž by si jediný agent jen těžko poradil nebo jej nedokázal vyřešit vůbec.

### Běžné scénáře použití

  * **Řešení složitých problémů**: Rozdělení rozsáhlého úkolu (například plánování firemní akce) na menší dílčí úkoly, které zpracovávají specializovaní agenti (například agent pro rozpočet, logistiku a marketing).
  * **Virtuální asistenti**: Hlavní asistenční agent deleguje úkoly, jako je plánování, průzkum a rezervace, na další specializované agenty.
  * **Automatizovaná tvorba obsahu**: Pracovní postup, v němž jeden agent připraví návrh obsahu, druhý zkontroluje jeho správnost a tón a třetí jej publikuje.

### Vzory systémů s více agenty

Systémy s více agenty lze uspořádat podle několika vzorů, které určují způsob jejich vzájemné interakce:

  * **Sekvenční**: Agenti pracují v předem určeném pořadí jako na výrobní lince. Výstup jednoho agenta se stává vstupem následujícího.
  * **Souběžný**: Agenti pracují paralelně na různých částech úkolu a jejich výsledky se na konci sloučí.
  * **Podmíněný**: Pracovní postup se řídí různými cestami podle výstupu agenta, podobně jako v příkazu if-then-else.

## 2\. Architektura Microsoft Agent Framework Workflow

Systém pracovních postupů Agent Framework je pokročilý orchestrační modul navržený ke správě složitých interakcí mezi více agenty. Je založený na architektuře grafu, která používá [model vykonávání ve stylu Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), v němž zpracování probíhá v synchronizovaných krocích zvaných „superkroky“.

### Základní komponenty

Architektura se skládá ze tří hlavních částí:

1.  **Vykonavatelé**: Jde o základní jednotky zpracování. V našich příkladech je `Agent` typem vykonavatele. Každý vykonavatel může mít několik obslužných rutin zpráv, které se automaticky vyvolají podle typu přijaté zprávy.
2.  **Hrany**: Určují cestu, kterou zprávy putují mezi vykonavateli. Hrany mohou mít podmínky, které umožňují dynamické směrování informací grafem pracovního postupu.
3.  **Pracovní postup**: Tato komponenta řídí celý proces, spravuje vykonavatele, hrany i celkový tok vykonávání. Zajišťuje zpracování zpráv ve správném pořadí a streamuje události, které umožňují sledovatelnost.

*Diagram znázorňující základní komponenty systému pracovních postupů.*

Tato struktura umožňuje vytvářet robustní a škálovatelné aplikace pomocí základních vzorů, jako jsou sekvenční řetězce, fan-out/a fan-in pro paralelní zpracování a logika switch-case pro podmíněné toky.

## 3\. Praktické příklady a analýza kódu

Nyní se podíváme, jak pomocí frameworku implementovat různé vzory pracovních postupů. U každého příkladu si prohlédneme kód v Pythonu i .NET.

### Příklad 1: Základní sekvenční pracovní postup

Jde o nejjednodušší vzor, v němž se výstup jednoho agenta předává přímo dalšímu. Náš scénář zahrnuje hotelového `FrontDesk` agenta, který doporučí cíl cesty a jehož doporučení pak zkontroluje `Concierge` agent.

*Diagram základního pracovního postupu FrontDesk –\> Concierge.*

#### Popis scénáře

Cestovatel požádá o doporučení v Paříži.

1.  Agent `FrontDesk` navržený tak, aby odpovídal stručně, doporučí návštěvu Louvru.
2.  Agent `Concierge` který upřednostňuje autentické zážitky, toto doporučení obdrží. Zkontroluje ho a navrhne lokálnější alternativu, kterou nenavštěvuje tolik turistů.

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

Dále se k vytvoření grafu použije `WorkflowBuilder` . Jako počáteční bod se nastaví `front_desk_agent` a vytvoří se hrana, která propojí jeho výstup s `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Nakonec se pracovní postup spustí s počátečním uživatelským zadáním.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analýza implementace

Implementace v .NET se řídí velmi podobnou logikou. Nejprve se definují konstanty pro názvy a pokyny agentů.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenti .NET sdílejí klienta Responses využívajícího model z projektu Microsoft Foundry. `WorkflowBuilder` směruje doporučení recepčního agenta k agentovi, který je kontroluje.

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

### Příklad 2: Vícekrokový sekvenční pracovní postup

Tento vzor rozšiřuje základní sekvenci o další agenty. Hodí se pro procesy, které vyžadují několik fází vylepšování nebo transformace.

#### Popis scénáře

Uživatel poskytne obrázek obývacího pokoje a požádá o cenovou nabídku na nábytek.

1.  **Prodejní agent**: Určí položky nábytku na obrázku a vytvoří jejich seznam.
2.  **Cenový agent**: Vezme seznam položek a připraví podrobný rozpis cen, včetně rozpočtové, střední a prémiové varianty.
3.  **Agent pro nabídku**: Převezme oceněný seznam a naformátuje ho jako formální cenovou nabídku v Markdownu.

*Diagram pracovního postupu Prodejní agent –\> Cenový agent –\> Agent pro nabídku.*

#### Analýza implementace v Pythonu

Definují se tři agenti, každý se specializovanou rolí. K vytvoření řetězce se sestaví pracovní postup pomocí `add_edge` : `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Vstupem je `ChatMessage` který obsahuje text i URI obrázku. Framework předává výstup každého agenta dalšímu v pořadí, dokud se nevytvoří výsledná nabídka.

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

#### .NET (C\#) Analýza implementace

Příklad v .NET odpovídá verzi v Pythonu. Vytvoří se tři agenti (`salesAgent`, `priceAgent`, `quoteAgent`) . Propojí je sekvenčně `WorkflowBuilder` .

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

Zpráva uživatele se sestaví z dat obrázku (ve formě bajtů) a textového zadání. Metoda `InProcessExecution.RunStreamingAsync` spustí pracovní postup a konečný výstup se zachytí ze streamu.

### Příklad 3: Souběžný pracovní postup

Tento vzor se používá, když lze úkoly provádět současně, a ušetřit tak čas. Zahrnuje fan-out k více agentům a fan-in, který slouží ke sloučení výsledků.

#### Popis scénáře

Uživatel požádá o naplánování výletu do Seattlu.

1.  **Dispečer (Fan-out)**: Požadavek uživatele se odešle dvěma agentům současně.
2.  **Výzkumný agent**: Prozkoumá zajímavá místa, počasí a důležité informace pro cestu do Seattlu v prosinci.
3.  **Plánovací agent**: Nezávisle vytvoří podrobný itinerář cesty rozdělený podle jednotlivých dnů.
4.  **Agregátor (Fan-in)**: Výstupy výzkumného a plánovacího agenta se shromáždí a společně předloží jako konečný výsledek.

*Diagram souběžného pracovního postupu výzkumného a plánovacího agenta.*

#### Analýza implementace v Pythonu

Notebook používá vykonavatele `InputDispatcher` k odeslání stejného požadavku oběma agentům. `WorkflowBuilder` Pak tuto zprávu rozešle a oba agenty určí jako výstupní vykonavatele:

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

Oba agenti obdrží původní požadavek nezávisle na sobě. Plánovací agent na jeho základě vytvoří itinerář; v tomto grafu nemůže využít odpověď výzkumného agenta. Streamujte výstupní události pracovního postupu, abyste každou odpověď označili jejím `event.executor_id`; pořadí dokončení se může lišit, proto nepřisuzujte odpovědím význam podle jejich pozice.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Pokud má plánovací agent využít zjištění výzkumného agenta, použijte místo fan-out sekvenční hranu:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sekvenční graf předá výstup výzkumného agenta plánovacímu agentovi ještě před jeho spuštěním. Ukázku tohoto vzoru najdete v příkladu [sekvenčního pracovního postupu](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) Analýza implementace

V .NET vyžaduje tento vzor výslovnější definici. Vytvoří se vlastní vykonavatelé (`ConcurrentStartExecutor` a `ConcurrentAggregationExecutor`) , kteří zajišťují logiku fan-out a fan-in.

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

Následně `WorkflowBuilder` použije `AddFanOutEdge` a `AddFanInBarrierEdge` k sestavení grafu s těmito vlastními vykonavateli a agenty.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Příklad 4: Podmíněný pracovní postup

Podmíněné pracovní postupy zavádějí větvení, díky němuž může systém na základě průběžných výsledků pokračovat různými cestami.

#### Popis scénáře

Tento pracovní postup automatizuje tvorbu a publikování technického návodu.

1.  **Evangelizační agent**: Napíše návrh návodu podle zadané osnovy a adres URL.
2.  **Agent pro kontrolu obsahu**: Zkontroluje návrh a ověří, zda má více než 200 slov.
3.  **Podmíněná větev**:
      * **Pokud je schválen (`Yes`)**: Pracovní postup pokračuje k `Publisher-Agent`.
      * **Pokud je zamítnut (`No`)**: Pracovní postup se zastaví a vypíše důvod zamítnutí.
4.  **Publikační agent**: Pokud je návrh schválen, tento agent uloží obsah do souboru Markdown.

#### Analýza implementace v Pythonu

Tento příklad používá vlastní funkci `select_targets`k implementaci podmíněné logiky. Tato funkce se předá `add_multi_selection_edge_group` a směruje pracovní postup podle pole `review_result` ve výstupu kontrolujícího agenta.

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

Vlastní vykonavatelé, například `to_reviewer_result` se používají k parsování výstupu agentů ve formátu JSON a jeho převodu na silně typované objekty, které může výběrová funkce zkontrolovat.

#### .NET (C\#) Analýza implementace

V .NET používá agent připravující návrh připojení Grounding with Bing Search v projektu. Strukturovaná odpověď kontrolujícího agenta se stane `ReviewResult`; typované podmínky hran vybírají publikování pomocí Code Interpreter nebo oznámení o nutnosti úprav.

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

Pouze `Yes` dosáhne `publishExecutor`; `No` odešle důvod a návrh zpět k úpravě. Vykonavatel kontroly odmítne jakoukoli jinou hodnotu.

## Závěr

Microsoft Agent Framework Workflow poskytuje robustní a flexibilní základ pro orchestraci složitých systémů s více agenty. Díky jeho grafové architektuře a základním komponentám mohou vývojáři navrhovat a implementovat propracované pracovní postupy v Pythonu i .NET. Ať už vaše aplikace vyžaduje jednoduché sekvenční zpracování, paralelní vykonávání nebo dynamickou podmíněnou logiku, framework nabízí nástroje pro vytváření výkonných, škálovatelných a typově bezpečných řešení využívajících AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->