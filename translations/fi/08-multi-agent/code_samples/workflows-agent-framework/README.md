# Moniagenttisovellusten rakentaminen Microsoft Agent Framework Workflowlla

Tässä opetusohjelmassa opit ymmärtämään ja rakentamaan moniagenttisovelluksia Microsoft Agent Frameworkin avulla. Tutustumme moniagenttijärjestelmien keskeisiin käsitteisiin, syvennymme kehyksen Workflow-komponentin arkkitehtuuriin ja käymme läpi käytännön esimerkkejä sekä Pythonissa että .NETissä erilaisista työnkulkumalleista.

### Microsoft Foundryn edellytykset ehdolliselle työnkululle

Oppitunnin 8 ehdollinen työnkulku edellyttää Foundry-projektia, jossa on käyttöönotto, joka tukee Responses APIa, rakenteista tulostetta ja esimerkin sisäänrakennettuja työkaluja. Se edellyttää myös maksullista **Grounding with Bing Search** resurssia, joka on yhdistetty projektiin. Sisäänkirjautuneella käyttäjätunnuksella on oltava **Foundry User** rooli projektissa sekä oikeus käyttää Bing-yhteyttä. Pyydä projektin järjestelmänvalvojaa, jolla on **Foundry Project Manager** luomaan tai muuttamaan yhteyttä. Katso [Kurssin käyttöönotto-ohjeista](../../../00-course-setup/README.md) Azureen kirjautumista ja yhteyden määrittämistä koskevat ohjeet.

## 1\. Moniagenttijärjestelmien ymmärtäminen

Tekoälyagentti on järjestelmä, jonka ominaisuudet ylittävät tavallisen suuren kielimallin (LLM:n). Se voi havainnoida ympäristöään, tehdä päätöksiä ja toimia tiettyjen tavoitteiden saavuttamiseksi. Moniagenttijärjestelmässä useat agentit tekevät yhteistyötä ratkaistakseen ongelman, jota yhden agentin olisi vaikea tai mahdoton ratkaista yksin.

### Yleisiä sovelluskohteita

  * **Monimutkaisten ongelmien ratkaiseminen**: Suuren tehtävän jakaminen (esimerkiksi koko yrityksen tapahtuman suunnittelun) pienempiin osatehtäviin, joita hoitavat erikoistuneet agentit (kuten budjetti-, logistiikka- ja markkinointiagentit).
  * **Virtuaaliavustajat**: Pääavustaja delegoi tehtäviä, kuten aikataulutusta, tutkimusta ja varausten tekemistä, muille erikoistuneille agenteille.
  * **Automaattinen sisällöntuotanto**: Työnkulku, jossa yksi agentti laatii sisällön, toinen tarkistaa sen paikkansapitävyyden ja sävyn ja kolmas julkaisee sen.

### Moniagenttimallit

Moniagenttijärjestelmät voidaan järjestää useilla tavoilla, jotka määrittävät, miten agentit ovat vuorovaikutuksessa:

  * **Peräkkäinen**: Agentit toimivat ennalta määritetyssä järjestyksessä kuin kokoonpanolinjalla. Yhden agentin tulosteesta tulee seuraavan agentin syöte.
  * **Rinnakkainen**: Agentit työskentelevät rinnakkain tehtävän eri osien parissa, ja niiden tulokset yhdistetään lopuksi.
  * **Ehdollinen**: Työnkulku etenee eri reittejä agentin tulosteen perusteella, samaan tapaan kuin if-then-else-lausekkeessa.

## 2\. Microsoft Agent Framework Workflow -arkkitehtuuri

Agent Frameworkin työnkulkujärjestelmä on edistynyt orkestrointimoottori, joka on suunniteltu hallitsemaan useiden agenttien monimutkaisia vuorovaikutuksia. Se perustuu graafipohjaiseen arkkitehtuuriin, jossa käytetään [Pregel-tyylistä suoritusmallia](https://kowshik.github.io/JPregel/pregel_paper.pdf), jossa käsittely tapahtuu synkronoiduissa vaiheissa, joita kutsutaan superstep-vaiheiksi.

### Keskeiset komponentit

Arkkitehtuuri koostuu kolmesta pääosasta:

1.  **Suoritusyksiköt**: Nämä ovat käsittelyn perusyksiköitä. Esimerkeissämme `Agent` on suoritusyksikön tyyppi. Jokaisella suoritusyksiköllä voi olla useita viestinkäsittelijöitä, jotka käynnistyvät automaattisesti vastaanotetun viestin tyypin perusteella.
2.  **Yhteydet**: Nämä määrittävät, mitä reittiä viestit kulkevat suoritusyksiköiden välillä. Yhteyksille voidaan määrittää ehtoja, jotka mahdollistavat tietojen dynaamisen reitityksen työnkulkukaaviossa.
3.  **Työnkulku**: Tämä komponentti orkestroi koko prosessin ja hallitsee suoritusyksiköitä, yhteyksiä ja suorituksen kokonaiskulkua. Se varmistaa, että viestit käsitellään oikeassa järjestyksessä, ja välittää tapahtumia havainnointia varten.

*Kaavio työnkulkujärjestelmän keskeisistä komponenteista.*

Tämän rakenteen avulla voidaan rakentaa vankkoja ja skaalautuvia sovelluksia käyttämällä perustason malleja, kuten peräkkäisiä ketjuja, hajautusta/ja yhdistämistä rinnakkaiskäsittelyssä sekä switch-case-logiikkaa ehdollisissa työnkuluissa.

## 3\. Käytännön esimerkkejä ja koodin analysointi

Tutustutaan nyt siihen, miten kehyksen avulla toteutetaan erilaisia työnkulkumalleja. Tarkastelemme jokaisessa esimerkissä sekä Python- että .NET-koodia.

### Tapaus 1: Peräkkäinen perustyönkulku

Tämä on yksinkertaisin malli, jossa yhden agentin tuloste välitetään suoraan toiselle. Esimerkissä hotellin `FrontDesk` agentti antaa matkasuosituksen, jonka sitten tarkistaa `Concierge` agentti.

*Kaavio perusmallin FrontDesk–\> Concierge-työnkulusta.*

#### Esimerkin tausta

Matkailija pyytää suositusta Pariisiin.

1.  Ensimmäinen agentti `FrontDesk` ehdottaa lyhyesti vierailua Louvren taidemuseossa.
2.  Toinen agentti `Concierge` saa tämän ehdotuksen. Se tarkistaa suosituksen ja antaa palautetta ehdottaen paikallisempaa ja vähemmän turistien suosimaa vaihtoehtoa.

#### Python-toteutuksen analyysi

Python-esimerkissä määrittelemme ensin kaksi agenttia ja luomme ne. Kummallakin on omat ohjeensa.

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

Seuraavaksi `WorkflowBuilder` rakennetaan graafi. `front_desk_agent` käynnistää työnkulun ja välittää vastauksensa `reviewer_agent`-agentille. Arvioijan vastaus on työnkulun tuloste.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Lopuksi työnkulku suoritetaan käyttäjän alkuperäisellä kehotteella.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) -toteutuksen analyysi

.NET-toteutus noudattaa hyvin samankaltaista logiikkaa. Ensin määritetään agenttien nimien ja ohjeiden vakiot.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-agentit käyttävät samaa mallipohjaista Responses-asiakasohjelmaa Microsoft Foundry -projektista. `WorkflowBuilder` reitittää vastaanoton suosituksen arvioijalle.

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

Tämän jälkeen työnkulku suoritetaan käyttäjän viestillä, ja tulokset välitetään virtana takaisin.

### Tapaus 2: Monivaiheinen peräkkäinen työnkulku

Tässä mallissa peräkkäistä työnkulkua laajennetaan lisäämällä mukaan useampia agentteja. Se sopii erinomaisesti prosesseihin, joissa tarvitaan useita vaiheita tuloksen hiomiseen tai muuntamiseen.

#### Esimerkin tausta

Käyttäjä pyytää huonekalutarjousta olohuoneen kuvauksen tai kuvan perusteella.

1.  **Sales-Agent**: Tunnistaa huonekalut ja laatii niistä luettelon.
2.  **Price-Agent**: Ottaa huonekaluluettelon ja antaa yksityiskohtaisen hintaerittelyn, joka sisältää edulliset, keskihintaiset ja premium-vaihtoehdot.
3.  **Quote-Agent**: Saa hinnoitellun luettelon ja muotoilee siitä virallisen tarjouksen Markdown-dokumentiksi.

*Kaavio Sales–\> Price–\> Quote-työnkulusta.*

#### Python-toteutuksen analyysi

Määritellään kolme agenttia, joilla kullakin on oma erikoistunut roolinsa. Työnkulku rakennetaan käyttämällä `add_edge` ketjun luomiseen: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Syötteenä on huoneen tekstimuotoinen kuvaus. Kukin agentti välittää vastauksensa seuraavalle. Tarjousagentin vastaus on työnkulun tuloste.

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

#### .NET (C\#) -toteutuksen analyysi

.NET-esimerkki vastaa Python-versiota. Luodaan kolme agenttia, (`salesAgent`, `priceAgent`, `quoteAgent`) ja ne yhdistetään peräkkäin `WorkflowBuilder` -komponentilla.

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

Käyttäjän viesti luodaan sekä kuvan datasta (tavuina) että tekstikehotteesta. `InProcessExecution.RunStreamingAsync` -metodi käynnistää työnkulun, ja lopullinen tuloste poimitaan tapahtumavirrasta.

### Tapaus 3: Rinnakkainen työnkulku

Tätä mallia käytetään, kun tehtävät voidaan suorittaa samanaikaisesti ajan säästämiseksi. Siinä työ hajautetaan usealle agentille ja tulokset yhdistetään.

#### Esimerkin tausta

Käyttäjä pyytää suunnittelemaan matkan Seattleen.

1.  **Dispatcher (Hajautus)**: Käyttäjän pyyntö lähetetään kahdelle agentille samanaikaisesti.
2.  **Researcher-Agent**: Tutkii Seattlen nähtävyyksiä, säätä ja joulukuiseen matkaan liittyviä keskeisiä huomioita.
3.  **Plan-Agent**: Laatii itsenäisesti yksityiskohtaisen päiväkohtaisen matkasuunnitelman.
4.  **Aggregator (Yhdistäminen)**: Tutkijan ja suunnittelijan tulokset kerätään yhteen ja esitetään yhdessä lopullisena tuloksena.

*Kaavio rinnakkaisesta Researcher- ja Planner-työnkulusta.*

#### Python-toteutuksen analyysi

Muistikirjassa käytetään `InputDispatcher` suoritusyksikköä saman pyynnön lähettämiseen molemmille agenteille. `WorkflowBuilder` hajauttaa sitten kyseisen viestin ja määrittää molemmat agentit tulosteen suoritusyksiköiksi:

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

Molemmat agentit saavat alkuperäisen pyynnön itsenäisesti. Suunnittelija laatii sen pohjalta matkasuunnitelman, mutta ei voi tässä graafissa hyödyntää tutkijan vastausta. Välitä työnkulun tulostetapahtumia virtana ja merkitse kumpikin vastaus sen `event.executor_id`perusteella; valmistumisjärjestys voi vaihdella, joten vastausten sijainnista ei pidä päätellä niiden merkitystä.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jos suunnittelijan täytyy hyödyntää tutkijan havaintoja, käytä hajautuksen sijaan peräkkäistä yhteyttä:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Peräkkäisessä graafissa tutkijan tuloste välitetään suunnittelijalle ennen kuin suunnittelija suoritetaan. Katso mallia [peräkkäisen työnkulun esimerkistä](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) -toteutuksen analyysi

.NETissä tämä malli vaatii täsmällisemmän määrittelyn. Mukautetut suoritusyksiköt (`ConcurrentStartExecutor` ja `ConcurrentAggregationExecutor`) luodaan hajautus- ja yhdistämislogiikan käsittelyä varten.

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

Tämän jälkeen `WorkflowBuilder` käyttää `AddFanOutEdge` - ja `AddFanInBarrierEdge` -komponentteja graafin rakentamiseen näiden mukautettujen suoritusyksiköiden ja agenttien avulla.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Tapaus 4: Ehdollinen työnkulku

Ehdollisissa työnkuluissa käytetään haarautumislogiikkaa, jonka avulla järjestelmä voi edetä eri reittejä välitulosten perusteella.

#### Esimerkin tausta

Tämä työnkulku automatisoi teknisen opetusohjelman luomisen ja julkaisemisen.

1.  **Evangelist-Agent**: Kirjoittaa opetusohjelman luonnoksen annetun rungon ja URL-osoitteiden perusteella.
2.  **ContentReviewer-Agent**: Tarkistaa luonnoksen ja sen, ylittääkö sanamäärä 200 sanaa.
3.  **Ehdollinen haara**:
      * **Jos hyväksytään (`Yes`)**: Työnkulku jatkuu `Publisher-Agent`.
      * **Jos hylätään (`No`)**: Työnkulku pysähtyy ja tulosteena annetaan hylkäyksen syy.
4.  **Publisher-Agent**: Jos luonnos hyväksytään, tämä agentti tallentaa sisällön Markdown-tiedostoon.

#### Python-toteutuksen analyysi

Tässä esimerkissä käytetään mukautettua funktiota, `select_targets`, ehdollisen logiikan toteuttamiseen. Tämä funktio välitetään `add_multi_selection_edge_group` -komponentille, joka ohjaa työnkulkua arvioijan tulosteen `review_result` kentän perusteella.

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

Mukautettuja suoritusyksiköitä, kuten `to_reviewer_result` , käytetään agenttien JSON-tulosteen jäsentämiseen ja muuntamiseen vahvasti tyypitetyiksi olioiksi, joita valintafunktio voi tarkastella.

#### .NET (C\#) -toteutuksen analyysi

.NETissä luonnoksen laatija käyttää projektin Grounding with Bing Search -yhteyttä. Arvioijan rakenteisesta vastauksesta tulee `ReviewResult`; tyypitetyt reunaehdot valitsevat joko Code Interpreter -julkaisijan tai muokkausilmoituksen.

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

Vain `Yes` päätyy `publishExecutor`; `No` lähettää syyn ja luonnoksen takaisin muokattavaksi. Arviointisuoritusyksikkö hylkää kaikki muut arvot.

## Yhteenveto

Microsoft Agent Framework Workflow tarjoaa vankan ja joustavan perustan monimutkaisten moniagenttijärjestelmien orkestrointiin. Graafipohjaisen arkkitehtuurinsa ja keskeisten komponenttiensa ansiosta kehittäjät voivat suunnitella ja toteuttaa kehittyneitä työnkulkuja sekä Pythonissa että .NETissä. Tarvitsipa sovelluksesi yksinkertaista peräkkäistä käsittelyä, rinnakkaista suorittamista tai dynaamista ehdollista logiikkaa, kehys tarjoaa työkalut tehokkaiden, skaalautuvien ja tyyppiturvallisten tekoälyratkaisujen rakentamiseen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->