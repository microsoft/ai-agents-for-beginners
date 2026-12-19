# Vytváranie aplikácií s viacerými agentmi pomocou Microsoft Agent Framework Workflow

Tento kurz vás prevedie porozumením aplikáciám s viacerými agentmi a ich vytváraním pomocou Microsoft Agent Framework. Preskúmame základné koncepty systémov s viacerými agentmi, podrobnejšie sa pozrieme na architektúru komponentu Workflow tohto frameworku a prejdeme si praktické príklady rôznych vzorov pracovných postupov v jazykoch Python aj .NET.

### Požiadavky Microsoft Foundry na podmienený pracovný postup

Podmienený pracovný postup v lekcii 8 vyžaduje projekt Foundry s nasadením, ktoré podporuje rozhranie Responses API, štruktúrovaný výstup a vstavané nástroje ukážky. Vyžaduje tiež platený zdroj **Grounding with Bing Search** pripojený k projektu. Prihlásená identita musí mať **Foundry User** v projekte a povolenie používať pripojenie Bing. Požiadajte správcu projektu s rolou **Foundry Project Manager** o vytvorenie alebo zmenu pripojenia. Pokyny na prihlásenie do Azure a nastavenie pripojenia nájdete v časti [Nastavenie kurzu](../../../00-course-setup/README.md) .

## 1\. Porozumenie systémom s viacerými agentmi

Agent AI je systém, ktorý presahuje možnosti štandardného veľkého jazykového modelu (LLM). Dokáže vnímať svoje prostredie, rozhodovať sa a konať s cieľom dosiahnuť konkrétne ciele. Systém s viacerými agentmi zahŕňa spoluprácu viacerých takýchto agentov pri riešení problému, ktorý by jeden agent sám zvládol len ťažko alebo vôbec.

### Bežné scenáre použitia

  * **Riešenie zložitých problémov**: Rozdelenie veľkej úlohy (napr. plánovania firemného podujatia) na menšie čiastkové úlohy, ktoré riešia špecializovaní agenti (napr. agent pre rozpočet, agent pre logistiku a agent pre marketing).
  * **Virtuálni asistenti**: Hlavný asistent deleguje úlohy, ako je plánovanie, prieskum a rezervácie, na ďalších špecializovaných agentov.
  * **Automatizovaná tvorba obsahu**: Pracovný postup, v ktorom jeden agent vytvorí návrh obsahu, druhý skontroluje jeho presnosť a tón a tretí ho zverejní.

### Vzory systémov s viacerými agentmi

Systémy s viacerými agentmi možno usporiadať podľa viacerých vzorov, ktoré určujú, ako spolu agenti komunikujú:

  * **Sekvenčný**: Agenti pracujú v preddefinovanom poradí ako na montážnej linke. Výstup jedného agenta sa stáva vstupom nasledujúceho.
  * **Súbežný**: Agenti paralelne pracujú na rôznych častiach úlohy a ich výsledky sa na konci zhromaždia.
  * **Podmienený**: Pracovný postup sa riadi rôznymi cestami podľa výstupu agenta, podobne ako príkaz if-then-else.

## 2\. Architektúra Workflow v Microsoft Agent Framework

Systém pracovných postupov Agent Framework je pokročilý nástroj na orchestráciu, navrhnutý na riadenie zložitých interakcií medzi viacerými agentmi. Je založený na grafe, ktorý využíva [model vykonávania v štýle Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), v ktorom spracovanie prebieha v synchronizovaných krokoch nazývaných „superkroky“.

### Základné komponenty

Architektúru tvoria tri hlavné časti:

1.  **Vykonávače**: Ide o základné jednotky spracovania. V našich príkladoch je `Agent` typom vykonávača. Každý vykonávač môže mať viacero obslužných rutín správ, ktoré sa automaticky vyvolajú podľa typu prijatej správy.
2.  **Hrany**: Určujú cestu, ktorou správy prechádzajú medzi vykonávačmi. Hrany môžu mať podmienky, ktoré umožňujú dynamické smerovanie informácií v grafe pracovného postupu.
3.  **Workflow**: Tento komponent orchestruje celý proces, spravuje vykonávače, hrany a celkový tok vykonávania. Zabezpečuje spracovanie správ v správnom poradí a vysiela udalosti na účely pozorovateľnosti.

*Diagram znázorňujúci základné komponenty systému pracovných postupov.*

Táto štruktúra umožňuje vytvárať robustné a škálovateľné aplikácie pomocou základných vzorov, ako sú sekvenčné reťazce, rozvetvenie/a následné zlúčenie pri paralelnom spracovaní a logika switch-case pre podmienené toky.

## 3\. Praktické príklady a analýza kódu

Teraz sa pozrime, ako pomocou frameworku implementovať rôzne vzory pracovných postupov. Pri každom príklade si ukážeme kód v jazykoch Python aj .NET.

### Prípad 1: Základný sekvenčný pracovný postup

Ide o najjednoduchší vzor, pri ktorom sa výstup jedného agenta priamo odovzdá ďalšiemu. V našom scenári je hotelový `FrontDesk` agent, ktorý vytvorí odporúčanie na cestu a následne ho skontroluje `Concierge` agent.

*Diagram základného pracovného postupu Recepcia –\> Konzierž.*

#### Pozadie scenára

Cestovateľ požiada o odporúčanie v Paríži.

1.  Agent `FrontDesk` navrhnutý s dôrazom na stručnosť odporučí návštevu múzea Louvre.
2.  Agent `Concierge` uprednostňuje autentické zážitky a dostane tento návrh. Skontroluje odporúčanie a poskytne spätnú väzbu s návrhom lokálnejšej alternatívy, ktorá je menej turistická.

#### Analýza implementácie v Pythone

V príklade v jazyku Python najprv definujeme a vytvoríme oboch agentov, každého s konkrétnymi pokynmi.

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

Ďalej sa `WorkflowBuilder` použije na zostavenie grafu. Pracovný postup spustí `front_desk_agent` a odovzdá jeho odpoveď `reviewer_agent`. Odpoveď kontrolóra je výstupom pracovného postupu.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Nakoniec sa pracovný postup spustí s úvodnou výzvou používateľa.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) : analýza implementácie

Implementácia v .NET sa riadi veľmi podobnou logikou. Najprv sa definujú konštanty názvov a pokynov agentov.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenti .NET zdieľajú klienta Responses, ktorý využíva model z projektu Microsoft Foundry. `WorkflowBuilder` smeruje odporúčanie od recepcie ku kontrolórovi.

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

Pracovný postup sa potom spustí so správou používateľa a výsledky sa postupne streamujú.

### Prípad 2: Viackrokový sekvenčný pracovný postup

Tento vzor rozširuje základnú sekvenciu o ďalších agentov. Je ideálny pre procesy, ktoré vyžadujú viacero etáp dolaďovania alebo transformácie.

#### Pozadie scenára

Používateľ požiada o cenovú ponuku na nábytok na základe opisu alebo obrázka obývacej izby.

1.  **Sales-Agent**: Identifikuje jednotlivé kusy nábytku a vytvorí ich zoznam.
2.  **Price-Agent**: Prevezme zoznam položiek a pripraví podrobný rozpis cien vrátane cenových možností v rozpočtovej, strednej a prémiovej kategórii.
3.  **Quote-Agent**: Prevezme ocenený zoznam a naformátuje ho ako formálnu cenovú ponuku v Markdown.

*Diagram pracovného postupu Predaj –\> Cena –\> Cenová ponuka.*

#### Analýza implementácie v Pythone

Sú definovaní traja agenti, každý so špecializovanou úlohou. Pracovný postup sa zostaví pomocou `add_edge` na vytvorenie reťazca: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Vstupom je textový opis miestnosti. Každý agent odovzdá svoju odpoveď nasledujúcemu agentovi. Odpoveď agenta pre cenové ponuky je výstupom pracovného postupu.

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

#### .NET (C\#) : analýza implementácie

Príklad v .NET kopíruje verziu v Pythone. Vytvoria sa traja agenti (`salesAgent`, `priceAgent`, `quoteAgent`) . Prvok `WorkflowBuilder` ich prepája sekvenčne.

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

Správa používateľa sa zostaví s údajmi obrázka (vo forme bajtov) aj s textovou výzvou. Metóda `InProcessExecution.RunStreamingAsync` spustí pracovný postup a konečný výstup sa zachytí zo streamu.

### Prípad 3: Súbežný pracovný postup

Tento vzor sa používa, keď možno úlohy vykonávať súčasne, aby sa ušetril čas. Zahŕňa rozvetvenie do viacerých agentov a následné zhromaždenie výsledkov.

#### Pozadie scenára

Používateľ požiada o naplánovanie cesty do Seattlu.

1.  **Dispečer (Rozvetvenie)**: Požiadavka používateľa sa odošle dvom agentom súčasne.
2.  **Researcher-Agent**: Vyhľadá atrakcie, počasie a dôležité informácie pre cestu do Seattlu v decembri.
3.  **Plan-Agent**: Nezávisle vytvorí podrobný itinerár cesty rozdelený po jednotlivých dňoch.
4.  **Agregátor (Zlúčenie)**: Výstupy výskumníka aj plánovača sa zhromaždia a spoločne predložia ako konečný výsledok.

*Diagram súbežného pracovného postupu výskumníka a plánovača.*

#### Analýza implementácie v Pythone

Zápisník používa `InputDispatcher` vykonávač na odoslanie rovnakej požiadavky obom agentom. `WorkflowBuilder` potom túto správu rozvetví a oboch agentov určí ako výstupných vykonávačov:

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

Obaja agenti dostanú pôvodnú požiadavku nezávisle od seba. Plánovač na jej základe vytvorí itinerár; v tomto grafe nemôže použiť odpoveď výskumníka. Streamujte výstupné udalosti pracovného postupu a označte každú odpoveď podľa jej `event.executor_id`. Poradie dokončenia sa môže líšiť, preto nepriraďujte odpovediam význam podľa ich poradia.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ak plánovač musí použiť zistenia výskumníka, namiesto rozvetvenia použite sekvenčnú hranu:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sekvenčný graf odovzdá výstup výskumníka plánovačovi ešte pred spustením plánovača. Vzor nájdete v [príklade sekvenčného pracovného postupu](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) : analýza implementácie

V .NET si tento vzor vyžaduje explicitnejšiu definíciu. Vytvoria sa vlastné vykonávače (`ConcurrentStartExecutor` a `ConcurrentAggregationExecutor`) na zabezpečenie logiky rozvetvenia a zlúčenia.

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

Prvok `WorkflowBuilder` potom použije `AddFanOutEdge` a `AddFanInBarrierEdge` na zostavenie grafu s týmito vlastnými vykonávačmi a agentmi.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Prípad 4: Podmienený pracovný postup

Podmienené pracovné postupy zavádzajú vetvenie, vďaka ktorému môže systém podľa priebežných výsledkov pokračovať rôznymi cestami.

#### Pozadie scenára

Tento pracovný postup automatizuje tvorbu a publikovanie technického návodu.

1.  **Evangelist-Agent**: Napíše návrh návodu na základe zadanej osnovy a URL adries.
2.  **ContentReviewer-Agent**: Skontroluje návrh. Overí, či má viac ako 200 slov.
3.  **Podmienená vetva**:
      * **Ak je schválený (`Yes`)**: Pracovný postup pokračuje k `Publisher-Agent`.
      * **Ak je zamietnutý (`No`)**: Pracovný postup sa zastaví a vypíše dôvod zamietnutia.
4.  **Publisher-Agent**: Ak je návrh schválený, tento agent uloží obsah do súboru Markdown.

#### Analýza implementácie v Pythone

Tento príklad používa vlastnú funkciu `select_targets`, ktorá implementuje podmienenú logiku. Táto funkcia sa odovzdá prvku `add_multi_selection_edge_group` a podľa poľa `review_result` vo výstupe kontrolóra nasmeruje pracovný postup.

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

Na analýzu výstupu JSON od agentov a jeho prevod na objekty so silným typovaním, ktoré môže funkcia výberu preskúmať, sa používajú vlastné vykonávače, napríklad `to_reviewer_result` .

#### .NET (C\#) : analýza implementácie

V .NET používa autor návrhu v projekte pripojenie Grounding with Bing Search. Štruktúrovaná odpoveď kontrolóra sa stane objektom `ReviewResult`; typované podmienky hrán vyberú vydavateľa Code Interpreter alebo oznámenie o potrebe revízie.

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

Iba `Yes` prechádza do `publishExecutor`; `No` , ktoré odošle dôvod a návrh späť na revíziu. Vykonávač kontroly odmietne každú inú hodnotu.

## Záver

Microsoft Agent Framework Workflow poskytuje robustný a flexibilný základ na orchestráciu zložitých systémov s viacerými agentmi. Využitím jeho grafovej architektúry a základných komponentov môžu vývojári navrhovať a implementovať sofistikované pracovné postupy v jazykoch Python aj .NET. Či už vaša aplikácia vyžaduje jednoduché sekvenčné spracovanie, paralelné vykonávanie alebo dynamickú podmienenú logiku, framework ponúka nástroje na tvorbu výkonných, škálovateľných a typovo bezpečných riešení založených na umelej inteligencii.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->