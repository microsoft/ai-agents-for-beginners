# Kelių agentų programų kūrimas naudojant „Microsoft Agent Framework Workflow“

Šioje mokomojoje medžiagoje sužinosite, kaip suprasti ir kurti kelių agentų programas naudojant „Microsoft Agent Framework“. Aptarsime pagrindines kelių agentų sistemų sąvokas, išnagrinėsime sistemos komponento „Workflow“ architektūrą ir pateiksime praktinių pavyzdžių, kaip „Python“ ir .NET įgyvendinti skirtingus darbo eigos šablonus.

### „Microsoft Foundry“ sąlyginės darbo eigos prielaidos

8 pamokos sąlyginei darbo eigai reikia „Foundry“ projekto, kuriame būtų įdiegtas modelis, palaikantis „Responses API“, struktūrizuotą išvestį ir pavyzdyje integruotus įrankius. Taip pat reikia mokamos **„Grounding with Bing Search“** išteklių, prijungto prie projekto. Prisijungusi tapatybė turi turėti **„Foundry User“** vaidmenį projekte ir teisę naudoti „Bing“ ryšį. Paprašykite projekto administratoriaus, turinčio **„Foundry Project Manager“** vaidmenį, sukurti arba pakeisti ryšį. Vadovaukitės instrukcijomis [Kurso sąranka](../../../00-course-setup/README.md) dėl prisijungimo prie „Azure“ ir ryšio konfigūravimo.

## 1\. Kelių agentų sistemų supratimas

DI agentas – tai sistema, kurios galimybės platesnės nei įprasto didelio kalbos modelio (LLM). Jis gali suvokti savo aplinką, priimti sprendimus ir atlikti veiksmus konkretiems tikslams pasiekti. Kelių agentų sistemoje keli agentai bendradarbiauja spręsdami problemą, kurią vienam agentui būtų sunku arba neįmanoma išspręsti savarankiškai.

### Įprasti taikymo scenarijai

  * **Sudėtingų problemų sprendimas**: Didelės užduoties suskaidymas (pvz., visos įmonės renginio planavimas) į mažesnes po užduotis, kurias atlieka specializuoti agentai (pvz., biudžeto, logistikos ir rinkodaros agentai).
  * **Virtualieji asistentai**: Pagrindinis asistento agentas deleguoja tokias užduotis kaip planavimas, tyrimai ir rezervavimas kitiems specializuotiems agentams.
  * **Automatinis turinio kūrimas**: Darbo eiga, kurioje vienas agentas parengia turinio juodraštį, kitas patikrina jo tikslumą ir toną, o trečias jį paskelbia.

### Kelių agentų šablonai

Kelių agentų sistemos gali būti organizuojamos pagal kelis šablonus, nulemiančius jų tarpusavio sąveiką:

  * **Nuoseklus**: Agentai dirba iš anksto nustatyta tvarka, tarsi surinkimo linijoje. Vieno agento išvestis tampa kito agento įvestimi.
  * **Lygiagretus**: Agentai lygiagrečiai atlieka skirtingas užduoties dalis, o jų rezultatai pabaigoje sujungiami.
  * **Sąlyginis**: Darbo eiga pasuka skirtingais keliais, atsižvelgiant į agento išvestį, panašiai kaip sąlygoje if-then-else.

## 2\. „Microsoft Agent Framework Workflow“ architektūra

„Agent Framework“ darbo eigos sistema – tai pažangus orkestravimo variklis, skirtas sudėtingai kelių agentų sąveikai valdyti. Ji pagrįsta grafų architektūra ir naudoja [„Pregel“ tipo vykdymo modelį](https://kowshik.github.io/JPregel/pregel_paper.pdf), kuriame apdorojama sinchronizuotais žingsniais, vadinamais „superžingsniais“.

### Pagrindiniai komponentai

Architektūrą sudaro trys pagrindinės dalys:

1.  **Vykdikliai**: Tai pagrindiniai apdorojimo vienetai. Mūsų pavyzdžiuose `Agent` yra vykdiklio tipas. Kiekvienas vykdiklis gali turėti kelias pranešimų apdorojimo funkcijas, kurios automatiškai iškviečiamos pagal gauto pranešimo tipą.
2.  **Briaunos**: Jos apibrėžia, kokiu keliu pranešimai keliauja tarp vykdiklių. Briaunos gali turėti sąlygas, leidžiančias dinamiškai nukreipti informaciją darbo eigos grafu.
3.  **Darbo eiga**: Šis komponentas orkestruoja visą procesą, valdydamas vykdiklius, briaunas ir bendrą vykdymo eigą. Jis užtikrina, kad pranešimai būtų apdorojami tinkama tvarka, ir pateikia stebėjimui skirtus įvykius.

*Diagrama, vaizduojanti pagrindinius darbo eigos sistemos komponentus.*

Ši struktūra leidžia kurti patikimas ir lengvai plečiamas programas, naudojant pagrindinius šablonus, tokius kaip nuoseklios grandinės, išsišakojimas/ir rezultatų sujungimas lygiagrečiam apdorojimui bei „switch-case“ logika sąlyginiams srautams.

## 3\. Praktiniai pavyzdžiai ir kodo analizė

Dabar panagrinėkime, kaip naudojant sistemą įgyvendinti skirtingus darbo eigos šablonus. Kiekviename pavyzdyje apžvelgsime „Python“ ir .NET kodą.

### 1 atvejis: pagrindinė nuosekli darbo eiga

Tai paprasčiausias šablonas, kai vieno agento išvestis tiesiogiai perduodama kitam. Mūsų scenarijuje viešbučio `FrontDesk` agentas pateikia kelionės rekomendaciją, kurią peržiūri `Concierge` agentas.

*Pagrindinės registratūros ir konsjeržo darbo eigos\> diagrama.*

#### Scenarijaus aprašas

Keliautojas prašo rekomenduoti, ką aplankyti Paryžiuje.

1.  agentas, sukurtas trumpiems atsakymams pateikti, pasiūlo aplankyti Luvro muziejų. `FrontDesk` agentas, kuriam svarbios autentiškos patirtys, gauna šį pasiūlymą. Jis peržiūri rekomendaciją ir pateikia atsiliepimą, pasiūlydamas vietiškesnę, mažiau turistinę alternatyvą.
2.  „Python“ įgyvendinimo analizė `Concierge` „Python“ pavyzdyje pirmiausia apibrėžiame ir sukuriame du agentus, kiekvienam nustatydami konkrečias instrukcijas.

#### Tada

naudojamas grafui sudaryti. Jis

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

paleidžia darbo eigą ir perduoda savo atsakymą `WorkflowBuilder` agentui. Recenzento atsakymas tampa darbo eigos išvestimi. `front_desk_agent` Galiausiai darbo eiga vykdoma pateikus pradinę naudotojo užklausą. `reviewer_agent`.NET

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

C

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### įgyvendinimo analizė (.NET įgyvendinimo logika labai panaši. Pirmiausia apibrėžiamos agentų pavadinimų ir instrukcijų konstantos.\#) „ .NET“ agentai naudoja tą patį, modeliu pagrįstą „Responses“ klientą iš „Microsoft Foundry“ projekto.

nukreipia registratūros rekomendaciją recenzentui.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Tada darbo eiga paleidžiama su naudotojo pranešimu, o rezultatai pateikiami srautu. `WorkflowBuilder` 2 atvejis: kelių žingsnių nuosekli darbo eiga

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

Šis šablonas išplečia pagrindinę seką įtraukdamas daugiau agentų. Jis puikiai tinka procesams, kuriems reikia kelių tobulinimo arba transformavimo etapų.

### Scenarijaus aprašas

Naudotojas prašo pateikti baldų kainos pasiūlymą pagal svetainės aprašą arba vaizdą.

#### Pardavimo agentas

Nustato baldų elementus ir sudaro jų sąrašą.

1.  **Kainos agentas**: Paimą elementų sąrašą ir pateikia išsamų kainų išskaidymą, įskaitant biudžetinį, vidutinės klasės ir aukščiausios klasės variantus.
2.  **Pasiūlymo agentas**: Gauna įkainotų elementų sąrašą ir suformatuoja jį kaip oficialų pasiūlymo dokumentą „Markdown“ formatu.
3.  **Pardavimo, kainos ir pasiūlymo darbo eigos**: diagrama

*„Python“ įgyvendinimo analizė\> Apibrėžiami trys specializuotus vaidmenis atliekantys agentai. Darbo eiga sudaroma naudojant\> grandinei sukurti:.*

#### Įvestis – tekstinis kambario aprašas. Kiekvienas agentas perduoda savo atsakymą kitam. Pasiūlymo agento atsakymas tampa darbo eigos išvestimi.

.NET `add_edge` C `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

įgyvendinimo analizė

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

#### .NET pavyzdys atitinka „Python“ versiją. Sukuriami trys agentai (; juos nuosekliai susieja\#) .

Naudotojo pranešimas sudaromas iš vaizdo duomenų (`salesAgent`, `priceAgent`, `quoteAgent`) baitų pavidalu `WorkflowBuilder` ir teksto užklausos. Metodas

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

paleidžia darbo eigą, o galutinė išvestis paimama iš srauto. (3 atvejis: lygiagreti darbo eiga) Šis šablonas naudojamas, kai užduotis galima atlikti vienu metu ir taip sutaupyti laiko. Jis apima kelių agentų „išsišakojimą“ ir rezultatų sujungimą. `InProcessExecution.RunStreamingAsync` Scenarijaus aprašas

### Naudotojas prašo suplanuoti kelionę į Sietlą.

Paskirstytojas

#### Išsišakojimas

Naudotojo užklausa vienu metu siunčiama dviem agentams.

1.  **Tyrėjo agentas (Ieško informacijos apie lankytinas vietas, orus ir svarbiausius kelionės į Sietlą gruodį aspektus.)**: Plano agentas
2.  **Savarankiškai sudaro išsamų kelionės maršrutą pagal dienas.**: Rezultatų kaupiklis
3.  **Rezultatų sujungimas**: Tyrėjo ir planuotojo rezultatai surenkami ir pateikiami kartu kaip galutinis atsakymas.
4.  **Lygiagrečios tyrėjo ir planuotojo darbo eigos diagrama („Python“ įgyvendinimo analizė)**: Užrašinėje naudojamas

*vykdiklis tai pačiai užklausai abiem agentams siųsti..*

#### Tada tas vykdiklis išsišakoja, išsiųsdamas pranešimą abiem agentams ir nurodydamas juos kaip išvesties vykdiklius:

Abu agentai gauna pradinę užklausą nepriklausomai vienas nuo kito. Planuotojas pagal ją sudaro maršrutą; šiame grafe jis negali naudoti tyrėjo atsakymo. Perduokite darbo eigos išvesties įvykius srautu, kad prie kiekvieno atsakymo būtų nurodytas jo `InputDispatcher` ; užbaigimo tvarka gali skirtis, todėl nesiekite reikšmės su atsakymo pozicija. `WorkflowBuilder` Jei planuotojas turi naudoti tyrėjo išvadas, vietoj išsišakojimo naudokite nuoseklią briauną:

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

Nuosekliame grafe tyrėjo išvestis perduodama planuotojui prieš jam pradedant darbą. Šabloną rasite `event.executor_id`nuoseklios darbo eigos pavyzdyje

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

.

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

.NET [C](#case-2-multi-step-sequential-workflow) įgyvendinimo analizė

#### .NET sistemoje šį šabloną reikia apibrėžti aiškiau. Sukuriami pasirinktiniai vykdikliai (ir\#) išsišakojimo ir rezultatų sujungimo logikai įgyvendinti.

Tada (`ConcurrentStartExecutor` naudoja `ConcurrentAggregationExecutor`) ir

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

sudarydamas grafą su šiais pasirinktiniais vykdikliais ir agentais. `WorkflowBuilder` 4 atvejis: sąlyginė darbo eiga `AddFanOutEdge` Sąlyginės darbo eigos įtraukia išsišakojimo logiką, leidžiančią sistemai pasirinkti skirtingus kelius pagal tarpinius rezultatus. `AddFanInBarrierEdge` Scenarijaus aprašas

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Ši darbo eiga automatizuoja techninės mokomosios medžiagos kūrimą ir publikavimą.

Techninio turinio agentas

#### Pagal pateiktą planą ir URL parengia mokomosios medžiagos juodraštį.

Turinio recenzentas

1.  **Peržiūri juodraštį ir patikrina, ar jame daugiau nei 200 žodžių.**: Sąlyginis išsišakojimas
2.  **Jei patvirtinta**: Darbo eiga tęsiama iki
3.  **Jei atmesta**:
      * **Darbo eiga sustabdoma ir pateikiama atmetimo priežastis. (`Yes`)**: Publikavimo agentas `Publisher-Agent`.
      * **Jei juodraštis patvirtintas, šis agentas įrašo turinį į „Markdown“ failą. (`No`)**: „Python“ įgyvendinimo analizė
4.  **Šiame pavyzdyje sąlyginei logikai įgyvendinti naudojama pasirinktinė funkcija,**: . Ši funkcija perduodama

#### ir nukreipia darbo eigą pagal

recenzento išvesties lauką. `select_targets`Pasirinktiniai vykdikliai, tokie kaip `add_multi_selection_edge_group` , naudojami agentų JSON išvesčiai išanalizuoti ir paversti griežtai tipizuotais objektais, kuriuos gali tikrinti pasirinkimo funkcija. `review_result` .NET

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

C `to_reviewer_result` įgyvendinimo analizė

#### .NET sistemoje juodraščio rengėjas naudoja „Grounding with Bing Search“ ryšį su projektu. Struktūrizuotas recenzento atsakymas tampa (; tipizuotos briaunų sąlygos parenka „Code Interpreter“ publikavimo agentą arba pranešimą apie būtinybę taisyti.\#) Tik

pasiekia `ReviewResult`grąžina taisyti skirtą priežastį ir juodraštį. Recenzavimo vykdiklis atmeta bet kokią kitą reikšmę.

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

Išvada `Yes` „Microsoft Agent Framework Workflow“ suteikia patikimą ir lanksčią pagrindą sudėtingoms kelių agentų sistemoms orkestruoti. Naudodami grafais pagrįstą architektūrą ir pagrindinius komponentus, kūrėjai gali projektuoti ir įgyvendinti sudėtingas darbo eigas tiek „Python“, tiek .NET aplinkose. Nesvarbu, ar programai reikia paprasto nuoseklaus apdorojimo, lygiagretaus vykdymo, ar dinaminės sąlyginės logikos – ši sistema siūlo įrankius galingiems, lengvai plečiamiems ir saugiai tipizuotiems DI sprendimams kurti. `publishExecutor`; `No` .

## Išvada

„Microsoft Agent Framework Workflow“ suteikia patikimą ir lanksčią pagrindą sudėtingoms kelių agentų sistemoms orkestruoti. Naudodami grafais pagrįstą architektūrą ir pagrindinius komponentus, kūrėjai gali projektuoti ir įgyvendinti sudėtingas darbo eigas tiek „Python“, tiek .NET aplinkose. Nesvarbu, ar programai reikia paprasto nuoseklaus apdorojimo, lygiagretaus vykdymo, ar dinaminės sąlyginės logikos – ši sistema siūlo įrankius galingiems, lengvai plečiamiems ir saugiai tipizuotiems DI sprendimams kurti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->