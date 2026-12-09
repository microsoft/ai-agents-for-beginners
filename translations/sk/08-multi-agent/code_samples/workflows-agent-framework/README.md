# Vytváranie aplikácií s viacerými agentmi pomocou Microsoft Agent Framework Workflow

Tento kurz vás prevedie pochopením a vytváraním aplikácií s viacerými agentmi pomocou Microsoft Agent Framework. Preskúmame základné koncepty systémov s viacerými agentmi, ponoríme sa do architektúry komponentu Workflow tohto frameworku a ukážeme si praktické príklady rôznych vzorov pracovných postupov v jazykoch Python aj .NET.

### Požiadavky na Microsoft Foundry pre podmienený pracovný postup

Podmienený pracovný postup z lekcie 8 vyžaduje projekt Foundry s nasadením, ktoré podporuje Responses API, štruktúrovaný výstup a vstavané nástroje použité v ukážke. Vyžaduje tiež platený **Grounding with Bing Search** prostriedok pripojený k projektu. Prihlásená identita musí mať rolu **Foundry User** v projekte a povolenie používať pripojenie Bing. Požiadajte správcu projektu s rolou **Foundry Project Manager** o vytvorenie alebo zmenu pripojenia. Pokyny na prihlásenie do Azure a nastavenie pripojenia nájdete v časti [Nastavenie kurzu](../../../00-course-setup/README.md) .

## 1\. Pochopenie systémov s viacerými agentmi

Agent AI je systém, ktorý dokáže viac než štandardný veľký jazykový model (LLM). Dokáže vnímať svoje prostredie, rozhodovať sa a konať tak, aby dosiahol konkrétne ciele. Systém s viacerými agentmi zahŕňa spoluprácu viacerých takýchto agentov pri riešení problému, ktorý by jeden agent sám zvládal len ťažko alebo vôbec.

### Bežné scenáre použitia

  * **Riešenie zložitých problémov**: Rozdelenie veľkej úlohy ((napr. plánovania firemného podujatia)) na menšie čiastkové úlohy, ktoré riešia špecializovaní agenti ((napr. agent pre rozpočet, logistiku a marketing)).
  * **Virtuálni asistenti**: Hlavný asistent deleguje úlohy, ako je plánovanie, vyhľadávanie informácií a rezervovanie, na ďalších špecializovaných agentov.
  * **Automatizovaná tvorba obsahu**: Pracovný postup, v ktorom jeden agent pripraví návrh obsahu, druhý skontroluje jeho správnosť a tón a tretí ho zverejní.

### Vzory systémov s viacerými agentmi

Systémy s viacerými agentmi možno usporiadať podľa viacerých vzorov, ktoré určujú, ako spolupracujú:

  * **Postupné vykonávanie**: Agenti pracujú v určenom poradí ako na montážnej linke. Výstup jedného agenta sa stáva vstupom nasledujúceho.
  * **Súbežné vykonávanie**: Agenti pracujú paralelne na rôznych častiach úlohy a na konci sa ich výsledky skombinujú.
  * **Podmienené vykonávanie**: Pracovný postup sa uberá rôznymi cestami podľa výstupu agenta, podobne ako v príkaze if-then-else.

## 2\. Architektúra Workflow v Microsoft Agent Framework

Systém pracovných postupov v Agent Framework je pokročilý orchestračný modul určený na riadenie zložitých interakcií medzi viacerými agentmi. Je založený na architektúre grafu, ktorá využíva [model vykonávania v štýle Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), v ktorom spracovanie prebieha v synchronizovaných krokoch nazývaných „superkroky“.

### Základné komponenty

Architektúru tvoria tri hlavné časti:

1.  **Vykonávače**: Ide o základné jednotky spracovania. V našich príkladoch je `Agent` typom vykonávača. Každý vykonávač môže mať viacero obslužných rutín správ, ktoré sa automaticky vyvolajú podľa typu prijatej správy.
2.  **Hrany**: Určujú cestu, ktorou správy putujú medzi vykonávačmi. Hrany môžu mať podmienky, čo umožňuje dynamické smerovanie informácií v grafe pracovného postupu.
3.  **Pracovný postup**: Tento komponent riadi celý proces vrátane vykonávačov, hrán a celkového priebehu vykonávania. Zabezpečuje správne poradie spracovania správ a streamuje udalosti, vďaka čomu možno sledovať priebeh.

*Diagram znázorňujúci základné komponenty systému pracovných postupov.*

Táto štruktúra umožňuje vytvárať spoľahlivé a škálovateľné aplikácie pomocou základných vzorov, ako sú postupné reťazce, rozvetvenie/a opätovné spojenie pri paralelnom spracovaní či logika switch-case pre podmienené vetvenie.

## 3\. Praktické príklady a analýza kódu

Teraz sa pozrime, ako pomocou frameworku implementovať rôzne vzory pracovných postupov. Pri každom príklade si ukážeme kód v jazykoch Python aj .NET.

### Prípad 1: Základný postupný pracovný postup

Ide o najjednoduchší vzor, v ktorom sa výstup jedného agenta priamo odovzdá ďalšiemu. V našom scenári hotelový `FrontDesk` agent pripraví cestovné odporúčanie, ktoré následne skontroluje agent `Concierge` .

*Diagram základného pracovného postupu FrontDesk –\> Concierge.*

#### Východiskový scenár

Cestujúci požiada o odporúčanie v Paríži.

1.  Agent `FrontDesk` , navrhnutý tak, aby odpovedal stručne, odporučí návštevu múzea Louvre.
2.  Agent `Concierge` , ktorý uprednostňuje autentické zážitky, dostane toto odporúčanie. Skontroluje ho a poskytne spätnú väzbu, pričom navrhne lokálnejšiu alternatívu, ktorú nenavštevuje toľko turistov.

#### Analýza implementácie v Pythone

V príklade v Pythone najprv definujeme a vytvoríme dvoch agentov, každého s osobitnými pokynmi.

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

Ďalej sa použije `WorkflowBuilder` na zostavenie grafu. Ako východiskový bod sa nastaví `front_desk_agent` a vytvorí sa hrana, ktorá prepojí jeho výstup s `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Nakoniec sa pracovný postup spustí s úvodným pokynom používateľa.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analýza implementácie

Implementácia v .NET používa veľmi podobnú logiku. Najprv sa definujú konštanty pre názvy a pokyny agentov.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenti v .NET zdieľajú klienta Responses založeného na modeli z projektu Microsoft Foundry. `WorkflowBuilder` smeruje odporúčanie recepčného k recenzentovi.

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

Potom sa pracovný postup spustí so správou používateľa a výsledky sa priebežne streamujú späť.

### Prípad 2: Viackrokový postupný pracovný postup

Tento vzor rozširuje základnú postupnosť o ďalších agentov. Je ideálny pre procesy, ktoré si vyžadujú viacero fáz dolaďovania alebo transformácie.

#### Východiskový scenár

Používateľ poskytne obrázok obývacej izby a požiada o cenovú ponuku na nábytok.

1.  **Predajný agent**: Identifikuje kusy nábytku na obrázku a vytvorí ich zoznam.
2.  **Cenový agent**: Prevezme zoznam položiek a poskytne podrobný rozpis cien vrátane lacnejších, stredne drahých a prémiových možností.
3.  **Agent pre cenovú ponuku**: Dostane zoznam s cenami a naformátuje ho ako formálnu cenovú ponuku v Markdown.

*Diagram pracovného postupu Predaj –\> Cena –\> Cenová ponuka.*

#### Analýza implementácie v Pythone

Definujú sa traja agenti, každý so špecializovanou úlohou. Pracovný postup sa zostaví pomocou `add_edge` na vytvorenie reťazca: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Vstupom je `ChatMessage` obsahujúca text aj URI obrázka. Framework odovzdáva výstup každého agenta ďalšiemu v poradí, až kým nevznikne finálna cenová ponuka.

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

#### .NET (C\#) Analýza implementácie

Príklad v .NET zodpovedá verzii v Pythone. Vytvoria sa traja agenti (`salesAgent`, `priceAgent`, `quoteAgent`) . Komponent `WorkflowBuilder` ich prepojí v postupnom poradí.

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

Správa používateľa sa zostaví z údajov obrázka (vo forme bajtov) a textového pokynu. Metóda `InProcessExecution.RunStreamingAsync` spustí pracovný postup a finálny výstup sa zachytí zo streamu.

### Prípad 3: Súbežný pracovný postup

Tento vzor sa používa vtedy, keď možno úlohy vykonávať súčasne, aby sa ušetril čas. Zahŕňa rozvetvenie medzi viacerých agentov a následné spojenie ich výsledkov.

#### Východiskový scenár

Používateľ požiada o naplánovanie cesty do Seattlu.

1.  **Dispečer (Rozvetvenie)**: Požiadavka používateľa sa odošle dvom agentom súčasne.
2.  **Výskumný agent**: Vyhľadá informácie o atrakciách, počasí a dôležitých okolnostiach cesty do Seattlu v decembri.
3.  **Plánovací agent**: Nezávisle vytvorí podrobný itinerár cesty na jednotlivé dni.
4.  **Agregátor (Spojenie výsledkov)**: Výstupy výskumného aj plánovacieho agenta sa zhromaždia a spoločne predložia ako finálny výsledok.

*Diagram súbežného pracovného postupu výskumného a plánovacieho agenta.*

#### Analýza implementácie v Pythone

Notebook používa `InputDispatcher` vykonávač na odoslanie rovnakej požiadavky obom agentom. `WorkflowBuilder` Následne rozpošle túto správu obom agentom a určí ich ako výstupné vykonávače:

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

Obaja agenti dostanú pôvodnú požiadavku nezávisle od seba. Plánovač z nej vytvorí itinerár; v tomto grafe nemôže použiť odpoveď výskumného agenta. Streamujte výstupné udalosti pracovného postupu a označte každú odpoveď podľa jej `event.executor_id`; poradie dokončenia sa môže líšiť, preto nepriraďujte význam podľa pozície odpovede.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ak plánovač musí využiť zistenia výskumného agenta, namiesto rozvetvenia použite postupnú hranu:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

V postupnom grafe sa výstup výskumného agenta odovzdá plánovačovi ešte pred jeho spustením. Vzor nájdete v [príklade postupného pracovného postupu](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) Analýza implementácie

V .NET si tento vzor vyžaduje explicitnejšiu definíciu. Vytvoria sa vlastné vykonávače (`ConcurrentStartExecutor` a `ConcurrentAggregationExecutor`) na spracovanie logiky rozvetvenia a spojenia výsledkov.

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

Komponent `WorkflowBuilder` potom použije `AddFanOutEdge` a `AddFanInBarrierEdge` na zostavenie grafu s týmito vlastnými vykonávačmi a agentmi.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Prípad 4: Podmienený pracovný postup

Podmienené pracovné postupy zavádzajú vetvenie, ktoré systému umožňuje vyberať rôzne cesty na základe priebežných výsledkov.

#### Východiskový scenár

Tento pracovný postup automatizuje vytváranie a publikovanie technického návodu.

1.  **Evanjelizačný agent**: Napíše návrh návodu na základe zadanej osnovy a adries URL.
2.  **Agent na kontrolu obsahu**: Skontroluje návrh a overí, či má viac ako 200 slov.
3.  **Podmienená vetva**:
      * **Ak je schválený (`Yes`)**: Pracovný postup pokračuje k `Publisher-Agent`.
      * **Ak je zamietnutý (`No`)**: Pracovný postup sa zastaví a vypíše dôvod zamietnutia.
4.  **Agent na publikovanie**: Ak je návrh schválený, tento agent uloží obsah do súboru Markdown.

#### Analýza implementácie v Pythone

Tento príklad používa vlastnú funkciu, `select_targets`, na implementáciu podmienenej logiky. Táto funkcia sa odovzdá komponentu `add_multi_selection_edge_group` a nasmeruje pracovný postup podľa poľa `review_result` vo výstupe recenzenta.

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

Na spracovanie výstupu JSON od agentov a jeho konverziu na silne typované objekty, ktoré môže výberová funkcia skontrolovať, sa používajú vlastné vykonávače, ako napríklad `to_reviewer_result` .

#### .NET (C\#) Analýza implementácie

V .NET používa autor návrhu v projekte pripojenie Grounding with Bing Search. Štruktúrovaná odpoveď recenzenta sa zmení na `ReviewResult`; typované podmienky hrán vyberú buď vydavateľa Code Interpreter, alebo oznámenie o potrebe úprav.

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

Iba `Yes` dosiahne `publishExecutor`; `No` odošle dôvod a návrh späť na úpravu. Vykonávač kontroly zamietne každú inú hodnotu.

## Záver

Microsoft Agent Framework Workflow poskytuje spoľahlivý a flexibilný základ na orchestráciu zložitých systémov s viacerými agentmi. Vďaka architektúre založenej na grafoch a jej základným komponentom môžu vývojári navrhovať a implementovať sofistikované pracovné postupy v jazykoch Python aj .NET. Či vaša aplikácia vyžaduje jednoduché postupné spracovanie, paralelné vykonávanie alebo dynamickú podmienenú logiku, tento framework ponúka nástroje na vytváranie výkonných, škálovateľných a typovo bezpečných riešení založených na umelej inteligencii.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->