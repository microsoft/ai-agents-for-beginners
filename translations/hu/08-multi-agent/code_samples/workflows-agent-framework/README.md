# Többügynökös alkalmazások fejlesztése a Microsoft Agent Framework Workflow segítségével

Ez az oktatóanyag végigvezeti a többügynökös alkalmazások megértésén és fejlesztésén a Microsoft Agent Framework használatával. Megismerjük a többügynökös rendszerek alapfogalmait, elmélyedünk a keretrendszer Workflow összetevőjének architektúrájában, és gyakorlati példákon keresztül bemutatjuk a különböző munkafolyamat-mintákat Pythonban és .NET-ben.

### A feltételes munkafolyamat Microsoft Foundry-előfeltételei

A 8. leckében szereplő feltételes munkafolyamathoz olyan Foundry-projektre van szükség, amely rendelkezik a Responses API-t, a strukturált kimenetet és a példában beépített eszközöket támogató üzembe helyezéssel. Emellett szükség van egy fizetős **Grounding with Bing Search** erőforrás projekthez csatlakoztatva. A bejelentkezett identitásnak rendelkeznie kell a projektbeli **Foundry User** szerepkörrel és a Bing-kapcsolat használatára vonatkozó engedéllyel. A kapcsolat létrehozásához vagy módosításához kérj meg egy projektadminisztrátort, aki rendelkezik a **Foundry Project Manager** szerepkörrel. Az Azure-ba való bejelentkezéshez és a kapcsolat beállításához kövesd a [Kurzus beállítása](../../../00-course-setup/README.md) útmutatót.

## 1\. A többügynökös rendszerek megértése

Az AI-ügynök olyan rendszer, amely túlmutat a hagyományos nagyméretű nyelvi modell (LLM)képességein. Érzékeli a környezetét, döntéseket hoz és műveleteket hajt végre konkrét célok elérése érdekében. A többügynökös rendszerben több ilyen ügynök működik együtt olyan probléma megoldásán, amelyet egyetlen ügynök nehezen vagy egyáltalán nem tudna önállóan kezelni.

### Gyakori alkalmazási helyzetek

  * **Összetett problémák megoldása**: Egy nagy feladat kisebb részekre bontása (például egy vállalati rendezvény megtervezése) amelyeket specializált ügynökök kezelnek (például egy költségvetési, egy logisztikai és egy marketingügynök).
  * **Virtuális asszisztensek**: Egy elsődleges asszisztensügynök olyan feladatokat oszt ki más specializált ügynököknek, mint az időpont-egyeztetés, a kutatás és a foglalás.
  * **Automatizált tartalomkészítés**: Olyan munkafolyamat, amelyben az egyik ügynök megírja a tartalmat, egy másik ellenőrzi annak pontosságát és hangvételét, egy harmadik pedig közzéteszi.

### Többügynökös minták

A többügynökös rendszerek többféle mintába rendezhetők, amelyek meghatározzák az ügynökök közötti interakciót:

  * **Szekvenciális**: Az ügynökök előre meghatározott sorrendben dolgoznak, akár egy összeszerelő soron. Az egyik ügynök kimenete a következő bemenete lesz.
  * **Párhuzamos**: Az ügynökök párhuzamosan dolgoznak egy feladat különböző részein, az eredményeket pedig a végén összesítik.
  * **Feltételes**: A munkafolyamat az ügynök kimenetétől függően különböző útvonalakat követ, hasonlóan egy if-then-else utasításhoz.

## 2\. A Microsoft Agent Framework Workflow architektúrája

Az Agent Framework munkafolyamat-rendszere olyan fejlett vezénylőmotor, amelyet több ügynök összetett interakcióinak kezelésére terveztek. Gráfalapú architektúrára épül, és egy [Pregel-stílusú végrehajtási modellt](https://kowshik.github.io/JPregel/pregel_paper.pdf)használ, amelyben a feldolgozás szinkronizált, „szuperlépéseknek” nevezett lépésekben történik.

### Alapvető összetevők

Az architektúra három fő részből áll:

1.  **Végrehajtók**: Ezek az alapvető feldolgozóegységek. A példáinkban egy `Agent` a végrehajtók egyik típusa. Minden végrehajtóhoz több üzenetkezelő tartozhat, amelyek a fogadott üzenet típusa alapján automatikusan meghívódnak.
2.  **Élek**: Ezek határozzák meg az üzenetek útvonalát a végrehajtók között. Az élekhez feltételek rendelhetők, így az információ dinamikusan irányítható a munkafolyamat gráfjában.
3.  **Munkafolyamat**: Ez az összetevő vezényli a teljes folyamatot: kezeli a végrehajtókat, az éleket és a végrehajtás teljes folyamatát. Gondoskodik az üzenetek megfelelő sorrendű feldolgozásáról, és megfigyelhetőségi eseményeket továbbít.

*A munkafolyamat-rendszer alapvető összetevőit szemléltető ábra.*

Ez a struktúra lehetővé teszi robusztus és skálázható alkalmazások fejlesztését olyan alapvető mintákkal, mint a szekvenciális láncok, a fan-out/és a fan-in párhuzamos feldolgozáshoz, valamint a switch-case logika a feltételes folyamatokhoz.

## 3\. Gyakorlati példák és kódelemzés

Most nézzük meg, hogyan valósíthatók meg különböző munkafolyamat-minták a keretrendszerrel. Minden példához Python- és .NET-kódot is áttekintünk.

### 1. eset: Alapvető szekvenciális munkafolyamat

Ez a legegyszerűbb minta: az egyik ügynök kimenete közvetlenül a másikhoz kerül. A példában egy szállodai `FrontDesk` ügynök utazási ajánlást készít, amelyet ezután egy `Concierge` ügynök értékel.

*Az alapvető FrontDesk –\> Concierge munkafolyamat ábrája.*

#### A helyzet háttere

Egy utazó párizsi ajánlást kér.

1.  A `FrontDesk` ügynök tömören fogalmaz, és a Louvre Múzeum meglátogatását javasolja.
2.  A `Concierge` ügynök, amely a hiteles élményeket részesíti előnyben, megkapja ezt a javaslatot. Értékeli az ajánlást, majd egy helyibb, kevésbé turistás alternatívát javasol.

#### A Python-megvalósítás elemzése

A Python-példában először definiáljuk és létrehozzuk a két ügynököt, mindkettőt saját utasításokkal.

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

Ezután a `WorkflowBuilder` segítségével hozzuk létre a gráfot. A `front_desk_agent` elindítja a munkafolyamatot, és továbbítja a válaszát a `reviewer_agent`részére. A munkafolyamat kimenete az értékelő válasza.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Végül a munkafolyamat a kezdeti felhasználói prompttal fut le.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) megvalósításának elemzése

.NET-ben a megvalósítás logikája nagyon hasonló. Először konstansokat definiálunk az ügynökök nevéhez és utasításaihoz.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-ben az ügynökök a Microsoft Foundry-projektből származó, modellalapú Responses-ügyfelet használják közösen. `WorkflowBuilder` a recepciós ajánlását az értékelőhöz irányítja.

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

Ezután a munkafolyamat a felhasználó üzenetével fut le, az eredményeket pedig adatfolyamként kapjuk vissza.

### 2. eset: Többlépéses szekvenciális munkafolyamat

Ez a minta több ügynökkel bővíti az alapvető szekvenciát. Ideális olyan folyamatokhoz, amelyek több finomítási vagy átalakítási szakaszt igényelnek.

#### A helyzet háttere

Egy felhasználó nappalijának leírása vagy képe alapján kér árajánlatot bútorokra.

1.  **Sales-Agent**: Azonosítja a bútorokat, és listát készít róluk.
2.  **Price-Agent**: Átveszi a tételek listáját, és részletes árlebontást ad, költségtakarékos, középkategóriás és prémium lehetőségekkel.
3.  **Quote-Agent**: Átveszi az árazott listát, és Markdown-formátumú hivatalos árajánlattá alakítja.

*A Sales –\> Price –\> Quote munkafolyamat ábrája.*

#### A Python-megvalósítás elemzése

Három ügynököt definiálunk, mindegyiket specializált szerepkörrel. A munkafolyamatot a `add_edge` használatával állítjuk össze lánccá: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

A bemenet a helyiség szöveges leírása. Minden ügynök továbbítja a válaszát a következőnek. A munkafolyamat kimenete az ajánlatkészítő ügynök válasza.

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

#### .NET (C\#) megvalósításának elemzése

.NET-es példa a Python-verziót követi. Három ügynököt (`salesAgent`, `priceAgent`, `quoteAgent`) hozunk létre. A `WorkflowBuilder` kapcsolja össze őket szekvenciálisan.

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

A felhasználó üzenetét a képadatokkal együtt hozzuk létre (bájtként) és a szöveges prompttal. A `InProcessExecution.RunStreamingAsync` metódus indítja el a munkafolyamatot, a végső kimenetet pedig az adatfolyamból olvassuk ki.

### 3. eset: Párhuzamos munkafolyamat

Ezt a mintát akkor használjuk, ha a feladatok időmegtakarítás céljából egyidejűleg végezhetők el. Több ügynökhöz történő „fan-outot”, majd az eredmények összesítésére szolgáló „fan-int” alkalmaz.

#### A helyzet háttere

Egy felhasználó Seattle-be tervez utazást.

1.  **Irányító (Fan-out)**: A felhasználó kérése egyszerre két ügynökhöz kerül.
2.  **Researcher-Agent**: Seattle látnivalóiról, időjárásáról és a decemberi utazás fontos szempontjairól gyűjt információt.
3.  **Plan-Agent**: Önállóan részletes, napokra lebontott útitervet készít.
4.  **Összesítő (Fan-in)**: A kutató és az útvonaltervező kimenetét egyaránt összegyűjtjük, majd együtt jelenítjük meg végső eredményként.

*A párhuzamos kutatói és útvonaltervezői munkafolyamat ábrája.*

#### A Python-megvalósítás elemzése

A jegyzetfüzet egy `InputDispatcher` végrehajtót használ arra, hogy ugyanazt a kérést mindkét ügynöknek elküldje. `WorkflowBuilder` ezután szétosztja az üzenetet, és mindkét ügynököt kimeneti végrehajtóként jelöli meg:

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

Mindkét ügynök egymástól függetlenül kapja meg az eredeti kérést. Az útvonaltervező ebből a kérésből készíti el az útitervet; ebben a gráfban nem használhatja fel a kutató válaszát. A munkafolyamat kimeneti eseményeit adatfolyamként dolgozd fel, és minden választ a saját `event.executor_id`értékével címkézz; a befejezés sorrendje változhat, ezért ne rendelj jelentést a válaszok pozíciójához.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ha az útvonaltervezőnek fel kell használnia a kutató eredményeit, fan-out helyett használj szekvenciális élt:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

A szekvenciális gráf továbbítja a kutató kimenetét az útvonaltervezőnek, mielőtt az utóbbi futna. A mintáért lásd a [szekvenciális munkafolyamat példáját](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) megvalósításának elemzése

.NET-ben ez a minta kifejezettebb definíciót igényel. Egyéni végrehajtókat (`ConcurrentStartExecutor` és `ConcurrentAggregationExecutor`) hozunk létre a fan-out és fan-in logikájának kezelésére.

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

A `WorkflowBuilder` ezután a `AddFanOutEdge` és a `AddFanInBarrierEdge` segítségével építi fel a gráfot ezekkel az egyéni végrehajtókkal és az ügynökökkel.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 4. eset: Feltételes munkafolyamat

A feltételes munkafolyamatok elágazási logikát vezetnek be, így a rendszer a köztes eredményektől függően különböző útvonalakon haladhat tovább.

#### A helyzet háttere

Ez a munkafolyamat automatizálja egy műszaki oktatóanyag elkészítését és közzétételét.

1.  **Evangelist-Agent**: Vázlat és URL-ek alapján megírja az oktatóanyag első változatát.
2.  **ContentReviewer-Agent**: Ellenőrzi az első változatot. Megvizsgálja, hogy a szószám meghaladja-e a 200-at.
3.  **Feltételes elágazás**:
      * **Jóváhagyás esetén (`Yes`)**: A munkafolyamat továbbhalad a `Publisher-Agent`.
      * **Elutasítás esetén (`No`)**: A munkafolyamat leáll, és megadja az elutasítás indokát.
4.  **Publisher-Agent**: Ha az első változatot jóváhagyták, ez az ügynök Markdown-fájlba menti a tartalmat.

#### A Python-megvalósítás elemzése

Ez a példa egy egyéni függvényt használ, `select_targets`amellyel megvalósítja a feltételes logikát. Ezt a függvényt átadja a `add_multi_selection_edge_group` részére, amely az értékelő kimenetének `review_result` mezője alapján irányítja a munkafolyamatot.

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

Az olyan egyéni végrehajtókat, mint a `to_reviewer_result` arra használjuk, hogy feldolgozzák az ügynökök JSON-kimenetét, és erősen típusos objektumokká alakítsák, amelyeket a kiválasztó függvény megvizsgálhat.

#### .NET (C\#) megvalósításának elemzése

.NET-ben a szövegíró a projekt Grounding with Bing Search-kapcsolatát használja. Az értékelő strukturált válaszából `ReviewResult`lesz; a típusos élfeltételek a Code Interpreter-alapú közzétevőt vagy a javítási értesítést választják ki.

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

Csak a `Yes` jut el a `publishExecutor`; `No` küldi vissza az indokot és a piszkozatot javításra. Az értékelő végrehajtó minden más értéket elutasít.

## Összegzés

A Microsoft Agent Framework Workflow robusztus és rugalmas alapot biztosít összetett, többügynökös rendszerek vezényléséhez. Gráfalapú architektúrája és alapvető összetevői segítségével a fejlesztők kifinomult munkafolyamatokat tervezhetnek és valósíthatnak meg Pythonban és .NET-ben egyaránt. Akár egyszerű szekvenciális feldolgozásra, párhuzamos végrehajtásra vagy dinamikus feltételes logikára van szüksége az alkalmazásnak, a keretrendszer eszközöket kínál hatékony, skálázható és típusbiztos, mesterséges intelligenciával működő megoldások fejlesztéséhez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->