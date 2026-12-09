# Többügynökös alkalmazások fejlesztése a Microsoft Agent Framework Workflow használatával

Ez az oktatóanyag végigvezeti Önt a többügynökös alkalmazások megértésén és létrehozásán a Microsoft Agent Framework használatával. Megismerjük a többügynökös rendszerek alapfogalmait, elmélyedünk a keretrendszer Workflow összetevőjének architektúrájában, és gyakorlati példákon keresztül bemutatjuk a különböző munkafolyamat-mintákat Pythonban és .NET-ben.

### A feltételes munkafolyamat Microsoft Foundry-előfeltételei

A 8. lecke feltételes munkafolyamatához olyan Foundry-projekt szükséges, amely a Responses API-t, a strukturált kimenetet és a példában beépített eszközöket támogató üzembe helyezéssel rendelkezik. Emellett a projekthez csatlakoztatott, fizetős **Grounding with Bing Search** erőforrásra is szükség van. A bejelentkezett identitásnak **Foundry User** szerepkörrel kell rendelkeznie a projekten, és engedéllyel kell rendelkeznie a Bing-kapcsolat használatához. A kapcsolat létrehozásához vagy módosításához kérje meg a **Foundry Project Manager** szerepkörrel rendelkező projektadminisztrátort. Az Azure-ba való bejelentkezéshez és a kapcsolat beállításához kövesse a [Course Setup](../../../00-course-setup/README.md) útmutatóját.

## 1\. A többügynökös rendszerek megértése

Egy MI-ügynök olyan rendszer, amely túlmutat a hagyományos nagy nyelvi modellek (LLM-ek) képességein. Képes érzékelni a környezetét, döntéseket hozni és cselekvéseket végrehajtani meghatározott célok elérése érdekében. A többügynökös rendszerben több ilyen ügynök működik együtt olyan probléma megoldásán, amelyet egyetlen ügynök egyedül nehezen vagy egyáltalán nem tudna kezelni.

### Gyakori alkalmazási forgatókönyvek

  * **Összetett problémamegoldás**: Egy nagy feladat (például egy vállalati rendezvény megtervezése) kisebb részfeladatokra bontása, amelyeket specializált ügynökök kezelnek (például költségvetési, logisztikai és marketingügynök).
  * **Virtuális asszisztensek**: Egy elsődleges asszisztensügynök olyan feladatokat delegál más specializált ügynököknek, mint az időpont-egyeztetés, a kutatás és a foglalás.
  * **Automatizált tartalomkészítés**: Olyan munkafolyamat, amelyben az egyik ügynök megírja a tartalom első változatát, egy másik ellenőrzi annak pontosságát és hangvételét, egy harmadik pedig közzéteszi.

### Többügynökös minták

A többügynökös rendszerek többféle mintába rendezhetők, amelyek meghatározzák, hogyan működnek együtt:

  * **Szekvenciális**: Az ügynökök előre meghatározott sorrendben dolgoznak, mint egy futószalagon. Az egyik ügynök kimenete a következő bemenetévé válik.
  * **Párhuzamos**: Az ügynökök egy feladat különböző részein dolgoznak párhuzamosan, az eredményeket pedig a végén összesítik.
  * **Feltételes**: A munkafolyamat az ügynök kimenetétől függően különböző útvonalakat követ, hasonlóan egy if-then-else utasításhoz.

## 2\. A Microsoft Agent Framework Workflow architektúrája

Az Agent Framework munkafolyamat-rendszere egy fejlett vezénylőmotor, amelyet több ügynök közötti összetett interakciók kezelésére terveztek. Gráfalapú architektúrára épül, amely a [Pregel-stílusú végrehajtási modellt](https://kowshik.github.io/JPregel/pregel_paper.pdf) használja. A feldolgozás szinkronizált, „szuperlépéseknek” nevezett lépésekben történik.

### Alapvető összetevők

Az architektúra három fő részből áll:

1.  **Végrehajtók**: Ezek az alapvető feldolgozóegységek. Példáinkban egy `Agent` a végrehajtók egyik típusa. Minden végrehajtó több üzenetkezelővel is rendelkezhet, amelyeket a rendszer automatikusan meghív a kapott üzenet típusa alapján.
2.  **Élek**: Ezek határozzák meg az üzenetek útvonalát a végrehajtók között. Az élekhez feltételek rendelhetők, így az információk dinamikusan irányíthatók a munkafolyamat gráfjában.
3.  **Munkafolyamat**: Ez az összetevő vezényli a teljes folyamatot, kezelve a végrehajtókat, az éleket és a végrehajtás egészének menetét. Gondoskodik arról, hogy az üzenetek a megfelelő sorrendben kerüljenek feldolgozásra, és a megfigyelhetőség érdekében eseményeket továbbít.

*A munkafolyamat-rendszer alapvető összetevőit bemutató ábra.*

Ez a struktúra lehetővé teszi robusztus és méretezhető alkalmazások létrehozását olyan alapvető minták használatával, mint a szekvenciális láncok, a párhuzamos feldolgozáshoz használt szétosztás és összegyűjtés, valamint a feltételes folyamatokhoz alkalmazott switch-case logika.

## 3\. Gyakorlati példák és kódelemzés

Most nézzük meg, hogyan valósíthatók meg különböző munkafolyamat-minták a keretrendszer használatával. Minden példánál Python- és .NET-kódot is megvizsgálunk.

### 1. eset: Alapvető szekvenciális munkafolyamat

Ez a legegyszerűbb minta, amelyben az egyik ügynök kimenete közvetlenül egy másikhoz kerül. A forgatókönyvünkben egy szállodai `FrontDesk` ügynök utazási javaslatot tesz, amelyet aztán egy `Concierge` ügynök ellenőriz.

*Az alapvető FrontDesk -\> Concierge munkafolyamat ábrája.*

#### A forgatókönyv háttere

Egy utazó párizsi ajánlást kér.

1.  A tömör válaszokra tervezett `FrontDesk` ügynök a Louvre Múzeum meglátogatását javasolja.
2.  A hiteles élményeket előnyben részesítő `Concierge` ügynök megkapja ezt a javaslatot. Ellenőrzi az ajánlást, visszajelzést ad, és egy helyibb, kevésbé turistás alternatívát javasol.

#### A Python-megvalósítás elemzése

A Python-példában először meghatározzuk és létrehozzuk a két ügynököt, mindegyikhez konkrét utasításokat rendelve.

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

Ezután a gráf felépítéséhez a `WorkflowBuilder` elemet használjuk. A `front_desk_agent` lesz a kezdőpont, és egy él kapcsolja össze a kimenetét a `reviewer_agent` elemmel.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Végül a munkafolyamat a kezdeti felhasználói kéréssel indul.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### A .NET- (C\#-) megvalósítás elemzése

A .NET-megvalósítás nagyon hasonló logikát követ. Először konstansokat definiálunk az ügynökök neveihez és utasításaihoz.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

A .NET-ügynökök a Microsoft Foundry-projekt egy modellalapú Responses-kliensét használják közösen. A `WorkflowBuilder` a recepció ajánlását továbbítja az ellenőrzőnek.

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

Ezután a munkafolyamat a felhasználó üzenetével fut le, az eredményeket pedig streamként továbbítja.

### 2. eset: Többlépéses szekvenciális munkafolyamat

Ez a minta az alapvető sorrendet további ügynökökkel bővíti. Ideális olyan folyamatokhoz, amelyek több finomítási vagy átalakítási szakaszt igényelnek.

#### A forgatókönyv háttere

Egy felhasználó elküldi a nappalija képét, és bútorajánlatot kér.

1.  **Sales-Agent**: Azonosítja a képen látható bútorokat, és listát készít róluk.
2.  **Price-Agent**: Átveszi a tételek listáját, és részletes árlebontást készít, költségkímélő, középkategóriás és prémium lehetőségekkel.
3.  **Quote-Agent**: Megkapja az árazott listát, és hivatalos ajánlatdokumentummá formázza Markdownban.

*A Sales -\> Price -\> Quote munkafolyamat ábrája.*

#### A Python-megvalósítás elemzése

Három ügynököt definiálunk, mindegyiknek saját szakterületet rendelve. A munkafolyamatot a `add_edge` használatával állítjuk össze, láncot létrehozva: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

A bemenet egy `ChatMessage`, amely a szöveg mellett a kép URI-ját is tartalmazza. A keretrendszer továbbítja az egyes ügynökök kimenetét a következőnek a sorozatban, amíg el nem készül a végleges ajánlat.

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

#### A .NET- (C\#-) megvalósítás elemzése

A .NET-példa a Python-változatot követi. Létrehozzuk a három ügynököt (`salesAgent`, `priceAgent`, `quoteAgent`). A `WorkflowBuilder` szekvenciálisan kapcsolja össze őket.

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

A felhasználó üzenetét úgy állítjuk össze, hogy az képadatokat (bájttömbként) és szöveges kérést is tartalmazzon. A `InProcessExecution.RunStreamingAsync` metódus elindítja a munkafolyamatot, a végső kimenetet pedig a streamből nyerjük ki.

### 3. eset: Párhuzamos munkafolyamat

Ezt a mintát akkor használjuk, ha időmegtakarítás céljából a feladatok párhuzamosan is elvégezhetők. Több ügynökhöz történő „szétosztást”, majd az eredmények összesítéséhez „összegyűjtést” alkalmaz.

#### A forgatókönyv háttere

Egy felhasználó Seattle-i utazás megtervezését kéri.

1.  **Diszpécser (szétosztás)**: A felhasználó kérését egyszerre két ügynöknek küldi el.
2.  **Researcher-Agent**: Utánanéz Seattle látnivalóinak, időjárásának és a decemberi utazás szempontjából fontos tudnivalóknak.
3.  **Plan-Agent**: Ettől függetlenül részletes, napokra lebontott útitervet készít.
4.  **Összesítő (összegyűjtés)**: A kutató és az útiterv-készítő kimeneteit összegyűjti, és a végeredményként együtt jeleníti meg.

*A párhuzamos Researcher és Planner munkafolyamat ábrája.*

#### A Python-megvalósítás elemzése

A jegyzetfüzet egy `InputDispatcher` végrehajtót használ, hogy ugyanazt a kérést mindkét ügynöknek elküldje. A `WorkflowBuilder` ezután szétosztja az üzenetet, és mindkét ügynököt kimeneti végrehajtóként jelöli ki:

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

Mindkét ügynök egymástól függetlenül kapja meg az eredeti kérést. Az útiterv-készítő ebből a kérésből állítja össze az útitervet; ebben a gráfban nem használhatja fel a kutató válaszát. Streamelje a munkafolyamat kimeneti eseményeit, hogy minden választ a hozzá tartozó `event.executor_id` alapján címkézzen; a befejezési sorrend változhat, ezért ne tulajdonítson jelentőséget a válaszok sorrendi pozíciójának.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ha az útiterv-készítőnek fel kell használnia a kutató eredményeit, a szétosztás helyett használjon szekvenciális élt:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

A szekvenciális gráf az útiterv-készítő futtatása előtt továbbítja neki a kutató kimenetét. A mintát lásd a [szekvenciális munkafolyamat példájában](#case-2-multi-step-sequential-workflow).

#### A .NET- (C\#-) megvalósítás elemzése

.NET-ben ez a minta részletesebb meghatározást igényel. Egyéni végrehajtókat (`ConcurrentStartExecutor` és `ConcurrentAggregationExecutor`) hozunk létre a szétosztási és összegyűjtési logika kezeléséhez.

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

A `WorkflowBuilder` ezután a `AddFanOutEdge` és a `AddFanInBarrierEdge` használatával állítja össze a gráfot ezekből az egyéni végrehajtókból és az ügynökökből.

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

#### A forgatókönyv háttere

Ez a munkafolyamat egy technikai oktatóanyag létrehozását és közzétételét automatizálja.

1.  **Evangelist-Agent**: Egy adott vázlat és URL-ek alapján megírja az oktatóanyag első változatát.
2.  **ContentReviewer-Agent**: Ellenőrzi a szöveget, többek között azt, hogy meghaladja-e a 200 szót.
3.  **Feltételes elágazás**:
      * **Ha jóváhagyva (`Yes`)**: A munkafolyamat a `Publisher-Agent` elemhez lép tovább.
      * **Ha elutasítva (`No`)**: A munkafolyamat leáll, és megjeleníti az elutasítás okát.
4.  **Publisher-Agent**: Ha a vázlatot jóváhagyják, ez az ügynök Markdown-fájlba menti a tartalmat.

#### A Python-megvalósítás elemzése

Ez a példa egy egyéni `select_targets` függvénnyel valósítja meg a feltételes logikát. Ezt a függvényt átadjuk a `add_multi_selection_edge_group` elemnek, amely az ellenőrző kimenetének `review_result` mezője alapján irányítja a munkafolyamatot.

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

Az ügynökök JSON-kimenetének elemzésére, majd erősen típusos objektumokká alakítására, amelyeket a kiválasztási függvény vizsgálhat, olyan egyéni végrehajtókat használunk, mint a `to_reviewer_result`.

#### A .NET- (C\#-) megvalósítás elemzése

.NET-ben a vázlatíró a projekt Grounding with Bing Search-kapcsolatát használja. Az ellenőrző strukturált válaszából `ReviewResult` lesz; a típusos élfeltételek választják ki a Code Interpretert használó közzétevőt vagy a javítási értesítést.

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

Csak a `Yes` jut el a `publishExecutor` elemhez; a `No` visszaküldi az indoklást és a vázlatot javításra. Az ellenőrző végrehajtó minden más értéket elutasít.

## Összegzés

A Microsoft Agent Framework Workflow robusztus és rugalmas alapot biztosít összetett, többügynökös rendszerek vezényléséhez. A gráfalapú architektúra és az alapvető összetevők kihasználásával a fejlesztők kifinomult munkafolyamatokat tervezhetnek és valósíthatnak meg Pythonban és .NET-ben egyaránt. Akár egyszerű szekvenciális feldolgozásra, párhuzamos végrehajtásra vagy dinamikus feltételes logikára van szüksége az alkalmazásának, a keretrendszer olyan eszközöket kínál, amelyekkel hatékony, méretezhető és típusbiztos MI-alapú megoldások hozhatók létre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->