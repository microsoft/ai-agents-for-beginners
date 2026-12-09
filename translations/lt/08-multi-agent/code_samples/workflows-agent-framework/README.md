# Kelių agentų programų kūrimas naudojant „Microsoft Agent Framework“ darbo eigą

Šiame vadove sužinosite, kaip suprasti ir kurti kelių agentų programas naudojant „Microsoft Agent Framework“. Aptarsime pagrindines kelių agentų sistemų sąvokas, išnagrinėsime sistemos komponento „Workflow“ architektūrą ir pateiksime praktinių skirtingų darbo eigos šablonų pavyzdžių su „Python“ ir .NET.

### „Microsoft Foundry“ sąlyginės darbo eigos būtinosios sąlygos

8 pamokos sąlyginei darbo eigai reikalingas „Foundry“ projektas su diegimu, palaikančiu „Responses“ API, struktūrizuotą išvestį ir pavyzdyje integruotus įrankius. Taip pat projektas turi būti prijungtas prie mokamo **„Grounding with Bing Search“** ištekliaus. Prisijungusi tapatybė projekte turi turėti **„Foundry User“** vaidmenį ir leidimą naudoti „Bing“ ryšį. Paprašykite projekto administratoriaus, turinčio **„Foundry Project Manager“** vaidmenį, sukurti arba pakeisti ryšį. Vadovaukitės [kurso sąranka](../../../00-course-setup/README.md), kad prisijungtumėte prie „Azure“ ir sukonfigūruotumėte ryšį.

## 1\. Kelių agentų sistemų supratimas

DI agentas – tai sistema, kurios galimybės viršija įprasto didelio kalbos modelio (LLM) galimybes. Jis gali suvokti aplinką, priimti sprendimus ir atlikti veiksmus, kad pasiektų konkrečius tikslus. Kelių agentų sistemą sudaro keli tokie agentai, bendradarbiaujantys spręsdami problemą, kurią vienam agentui būtų sunku arba neįmanoma išspręsti savarankiškai.

### Įprasti taikymo scenarijai

  * **Sudėtingų problemų sprendimas**: Didelė užduotis (pvz., visos įmonės renginio planavimas) suskaidoma į mažesnes užduotis, kurias atlieka specializuoti agentai (pvz., biudžeto, logistikos ir rinkodaros agentai).
  * **Virtualieji asistentai**: Pagrindinis asistento agentas deleguoja tokias užduotis kaip tvarkaraščio sudarymas, tyrimai ir rezervavimas kitiems specializuotiems agentams.
  * **Automatizuotas turinio kūrimas**: Darbo eiga, kurioje vienas agentas parengia turinio juodraštį, kitas patikrina jo tikslumą ir toną, o trečias jį paskelbia.

### Kelių agentų šablonai

Kelių agentų sistemas galima organizuoti pagal kelis šablonus, kurie nusako jų sąveiką:

  * **Nuoseklus**: Agentai dirba iš anksto nustatyta tvarka, tarsi surinkimo linijoje. Vieno agento išvestis tampa kito agento įvestimi.
  * **Lygiagretus**: Agentai lygiagrečiai dirba su skirtingomis užduoties dalimis, o jų rezultatai pabaigoje apjungiami.
  * **Sąlyginis**: Darbo eiga pasirenka skirtingus kelius pagal agento išvestį, panašiai kaip sąlygoje „jei–tada–kitu atveju“.

## 2\. „Microsoft Agent Framework“ darbo eigos architektūra

„Agent Framework“ darbo eigos sistema yra pažangus orkestravimo mechanizmas, skirtas sudėtingoms kelių agentų sąveikoms valdyti. Ji sukurta pagal grafais pagrįstą architektūrą ir naudoja [„Pregel“ tipo vykdymo modelį](https://kowshik.github.io/JPregel/pregel_paper.pdf), kuriame apdorojimas vyksta sinchronizuotais žingsniais, vadinamais „superžingsniais“.

### Pagrindiniai komponentai

Architektūrą sudaro trys pagrindinės dalys:

1.  **Vykdikliai**: Tai pagrindiniai apdorojimo vienetai. Mūsų pavyzdžiuose `Agent` yra vykdiklio tipas. Kiekvienas vykdiklis gali turėti kelias pranešimų apdorojimo funkcijas, kurios automatiškai iškviečiamos pagal gauto pranešimo tipą.
2.  **Briaunos**: Jos apibrėžia kelią, kuriuo pranešimai keliauja tarp vykdiklių. Briaunos gali turėti sąlygas, leidžiančias dinamiškai nukreipti informaciją darbo eigos grafu.
3.  **Darbo eiga**: Šis komponentas orkestruoja visą procesą – valdo vykdiklius, briaunas ir bendrą vykdymo eigą. Jis užtikrina, kad pranešimai būtų apdorojami tinkama tvarka, ir srautiniu būdu pateikia įvykius stebėsenai.

*Darbo eigos sistemos pagrindinius komponentus iliustruojanti diagrama.*

Ši struktūra leidžia kurti patikimas ir keičiamo mastelio programas, naudojant tokius pagrindinius šablonus kaip nuoseklios grandinės, išsišakojimas ir rezultatų sujungimas lygiagrečiam apdorojimui bei „switch-case“ logika sąlyginėms eigoms.

## 3\. Praktiniai pavyzdžiai ir kodo analizė

Dabar panagrinėkime, kaip naudojant sistemą įgyvendinti skirtingus darbo eigos šablonus. Kiekvienam pavyzdžiui apžvelgsime „Python“ ir .NET kodą.

### 1 atvejis: Pagrindinė nuosekli darbo eiga

Tai paprasčiausias šablonas, kai vieno agento išvestis tiesiogiai perduodama kitam. Mūsų scenarijuje viešbučio `FrontDesk` agentas pateikia kelionės rekomendaciją, kurią vėliau peržiūri `Concierge` agentas.

*Pagrindinės „FrontDesk“ -> „Concierge“ darbo eigos diagrama.*

#### Scenarijaus aprašymas

Keliautojas prašo rekomendacijos Paryžiuje.

1.  `FrontDesk` agentas, sukurtas glaustiems atsakymams teikti, pasiūlo aplankyti Luvro muziejų.
2.  `Concierge` agentas, pirmenybę teikiantis autentiškoms patirtims, gauna šį pasiūlymą. Jis įvertina rekomendaciją ir pateikia atsiliepimą, pasiūlydamas vietiškesnę, mažiau turistinę alternatyvą.

#### „Python“ įgyvendinimo analizė

„Python“ pavyzdyje pirmiausia apibrėžiame ir sukuriame du agentus, kiekvienam pateikdami konkrečias instrukcijas.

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

Tada grafui sudaryti naudojamas `WorkflowBuilder`. Kaip pradinis taškas nustatomas `front_desk_agent`, o jo išvestis sujungiama briauna su `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Galiausiai darbo eiga vykdoma pateikus pradinę naudotojo užklausą.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) įgyvendinimo analizė

.NET įgyvendinimo logika labai panaši. Pirmiausia apibrėžiamos agentų pavadinimų ir instrukcijų konstantos.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET agentai naudojasi bendru, modeliu pagrįstu „Responses“ klientu iš „Microsoft Foundry“ projekto. `WorkflowBuilder` nukreipia registratūros rekomendaciją peržiūrėtojui.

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

Tada darbo eiga paleidžiama su naudotojo pranešimu, o rezultatai pateikiami srautiniu būdu.

### 2 atvejis: Kelių etapų nuosekli darbo eiga

Šis šablonas išplečia pagrindinę seką įtraukdamas daugiau agentų. Jis puikiai tinka procesams, kuriuose reikia kelių tobulinimo ar transformavimo etapų.

#### Scenarijaus aprašymas

Naudotojas pateikia svetainės kambario nuotrauką ir prašo baldų kainos pasiūlymo.

1.  **Pardavimo agentas**: Nuotraukoje atpažįsta baldus ir sudaro jų sąrašą.
2.  **Kainų agentas**: Pagal pateiktą prekių sąrašą parengia išsamų kainų išskaidymą, įskaitant biudžetinius, vidutinės klasės ir aukščiausios klasės pasirinkimus.
3.  **Pasiūlymo agentas**: Gauna sąrašą su kainomis ir suformatuoja jį kaip oficialų kainos pasiūlymo dokumentą „Markdown“ formatu.

*„Pardavimas“ -> „Kaina“ -> „Pasiūlymas“ darbo eigos diagrama.*

#### „Python“ įgyvendinimo analizė

Apibrėžiami trys agentai, kurių kiekvienas atlieka specializuotą vaidmenį. Darbo eiga sudaroma naudojant `add_edge` ir sukuriant grandinę: `sales_agent` -> `price_agent` -> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Įvestis yra `ChatMessage`, kurį sudaro tekstas ir vaizdo URI. Sistema perduoda kiekvieno agento išvestį kitam sekos agentui, kol sukuriamas galutinis pasiūlymas.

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

#### .NET (C\#) įgyvendinimo analizė

.NET pavyzdys atitinka „Python“ versiją. Sukuriami trys agentai (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` juos sujungia nuosekliai.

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

Naudotojo pranešimas sudaromas iš vaizdo duomenų (baitų pavidalu) ir teksto užklausos. `InProcessExecution.RunStreamingAsync` metodas paleidžia darbo eigą, o galutinė išvestis paimama iš srauto.

### 3 atvejis: Lygiagreti darbo eiga

Šis šablonas naudojamas, kai užduotis galima atlikti vienu metu ir taip sutaupyti laiko. Jį sudaro kelių agentų pasiekimas („fan-out“) ir rezultatų apibendrinimas („fan-in“).

#### Scenarijaus aprašymas

Naudotojas prašo suplanuoti kelionę į Sietlą.

1.  **Paskirstytojas (išsišakojimas)**: Naudotojo užklausa vienu metu siunčiama dviem agentams.
2.  **Tyrėjo agentas**: Ieško informacijos apie lankytinas vietas, orus ir svarbiausius aspektus, į kuriuos reikėtų atsižvelgti keliaujant į Sietlą gruodį.
3.  **Plano agentas**: Savarankiškai sudaro išsamų kelionės planą kiekvienai dienai.
4.  **Apibendrintojas (sujungimas)**: Tyrėjo ir planuotojo rezultatai surenkami ir pateikiami kartu kaip galutinis atsakymas.

*Lygiagrečios tyrėjo ir planuotojo darbo eigos diagrama.*

#### „Python“ įgyvendinimo analizė

Užrašinėje naudojamas `InputDispatcher` vykdiklis, kad ta pati užklausa būtų išsiųsta abiem agentams. Tada `WorkflowBuilder` išsišakoja ir nurodo abu agentus kaip išvesties vykdiklius:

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

Abu agentai nepriklausomai gauna pradinę užklausą. Planuotojas pagal ją sudaro kelionės planą; šiame grafe jis negali naudoti tyrėjo atsakymo. Srautu perduodamus darbo eigos išvesties įvykius naudokite, kad kiekvieną atsakymą pažymėtumėte jo `event.executor_id`; užbaigimo tvarka gali skirtis, todėl atsakymų pozicijoms nepriskirkite reikšmės.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jei planuotojas turi naudoti tyrėjo išvadas, vietoj išsišakojimo naudokite nuoseklią briauną:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Nuosekliame grafe tyrėjo išvestis perduodama planuotojui prieš jam pradedant darbą. Šį šabloną rasite [nuoseklios darbo eigos pavyzdyje](#case-2-multi-step-sequential-workflow).

#### .NET (C\#) įgyvendinimo analizė

.NET aplinkoje šį šabloną reikia apibrėžti aiškiau. Sukuriami pasirinktiniai vykdikliai (`ConcurrentStartExecutor` ir `ConcurrentAggregationExecutor`), kurie apdoroja išsišakojimo ir rezultatų sujungimo logiką.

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

Tada `WorkflowBuilder` naudoja `AddFanOutEdge` ir `AddFanInBarrierEdge`, kad sudarytų grafą su šiais pasirinktiniais vykdikliais ir agentais.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 4 atvejis: Sąlyginė darbo eiga

Sąlyginėse darbo eigose naudojamas šakojimasis, leidžiantis sistemai pasirinkti skirtingus kelius pagal tarpinius rezultatus.

#### Scenarijaus aprašymas

Ši darbo eiga automatizuoja techninio vadovo kūrimą ir paskelbimą.

1.  **Techninis evangelistas**: Pagal pateiktą planą ir URL adresus parengia vadovo juodraštį.
2.  **Turinio peržiūros agentas**: Peržiūri juodraštį ir patikrina, ar jame yra daugiau nei 200 žodžių.
3.  **Sąlyginė šaka**:
      * **Jei patvirtinta (`Yes`)**: Darbo eiga tęsiama iki `Publisher-Agent`.
      * **Jei atmesta (`No`)**: Darbo eiga sustabdoma ir pateikiama atmetimo priežastis.
4.  **Skelbimo agentas**: Jei juodraštis patvirtintas, šis agentas išsaugo turinį „Markdown“ faile.

#### „Python“ įgyvendinimo analizė

Šiame pavyzdyje sąlyginei logikai įgyvendinti naudojama pasirinktinė funkcija `select_targets`. Ji perduodama funkcijai `add_multi_selection_edge_group` ir nukreipia darbo eigą pagal peržiūrėtojo išvesties lauką `review_result`.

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

Pasirinktiniai vykdikliai, tokie kaip `to_reviewer_result`, naudojami agentų JSON išvesčiai išanalizuoti ir paversti griežtai tipizuotais objektais, kuriuos gali tikrinti pasirinkimo funkcija.

#### .NET (C\#) įgyvendinimo analizė

.NET aplinkoje juodraščio rengėjas naudoja projekto „Grounding with Bing Search“ ryšį. Struktūrizuotas peržiūrėtojo atsakymas tampa `ReviewResult`; tipizuotos briaunų sąlygos parenka „Code Interpreter“ skelbėją arba pranešimą apie būtinybę pataisyti.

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

Tik `Yes` pasiekia `publishExecutor`; `No` grąžina priežastį ir juodraštį taisyti. Peržiūros vykdiklis atmeta bet kokią kitą reikšmę.

## Išvada

„Microsoft Agent Framework Workflow“ yra patikimas ir lankstus pagrindas sudėtingoms kelių agentų sistemoms orkestruoti. Pasitelkdami grafais pagrįstą architektūrą ir pagrindinius komponentus, kūrėjai gali projektuoti ir įgyvendinti sudėtingas darbo eigas „Python“ ir .NET aplinkose. Nesvarbu, ar programai reikia paprasto nuoseklaus apdorojimo, lygiagretaus vykdymo, ar dinaminės sąlyginės logikos, sistema suteikia įrankius galingiems, keičiamo mastelio ir saugiai tipizuotiems DI sprendimams kurti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->