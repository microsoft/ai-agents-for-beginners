# Moniagenttisovellusten rakentaminen Microsoft Agent Framework Workflowlla

Tämä opas johdattaa sinut moniagenttisovellusten ymmärtämiseen ja rakentamiseen Microsoft Agent Frameworkin avulla. Tutustumme multiagenttijärjestelmien keskeisiin käsitteisiin, perehdymme kehyksen Workflow-komponentin arkkitehtuuriin ja käymme läpi käytännön esimerkkejä sekä Pythonilla että .NETillä eri työnkulkumalleista.

### Microsoft Foundryn edellytykset ehdolliselle työnkululle

Oppitunnin 8 ehdollinen työnkulku edellyttää Foundry-projektia, jossa on käyttöönotto, joka tukee Responses APIa, jäsenneltyä tulostetta ja esimerkin sisäisiä työkaluja. Lisäksi se edellyttää projektin kanssa yhdistettyä maksullista **Grounding with Bing Search** -resurssia. Sisäänkirjautuneella käyttäjätunnuksella on oltava projektissa **Foundry User** -rooli ja oikeus käyttää Bing-yhteyttä. Pyydä projektin **Foundry Project Manager** -järjestelmänvalvojaa luomaan yhteys tai muuttamaan sitä. Seuraa [Kurssin määritysohjeita](../../../00-course-setup/README.md) Azureen kirjautumista ja yhteyden määrittämistä varten.

## 1\. Multiagenttijärjestelmien ymmärtäminen

Tekoälyagentti on järjestelmä, jonka ominaisuudet ylittävät tavallisen suuren kielimallin (LLM) kyvyt. Se voi havainnoida ympäristöään, tehdä päätöksiä ja ryhtyä toimiin tiettyjen tavoitteiden saavuttamiseksi. Multiagenttijärjestelmässä useat tällaiset agentit tekevät yhteistyötä ratkaistakseen ongelman, jota yksittäisen agentin olisi vaikea tai mahdotonta ratkaista yksin.

### Yleisiä sovellusskenaarioita

  * **Monimutkaisten ongelmien ratkaiseminen**: Suuren tehtävän (esim. koko yrityksen tapahtuman suunnittelun) jakaminen pienempiin osatehtäviin, joita hoitavat erikoistuneet agentit (esim. budjettiagentti, logistiikka-agentti ja markkinointiagentti).
  * **Virtuaaliavustajat**: Pääavustaja-agentti delegoi aikataulutuksen, tutkimuksen ja varausten kaltaisia tehtäviä muille erikoistuneille agenteille.
  * **Automaattinen sisällöntuotanto**: Työnkulku, jossa yksi agentti luonnostelee sisällön, toinen tarkistaa sen paikkansapitävyyden ja sävyn ja kolmas julkaisee sen.

### Multiagenttimallit

Multiagenttijärjestelmiä voidaan järjestää useiden mallien mukaisesti, ja malli määrittää, miten agentit ovat vuorovaikutuksessa:

  * **Peräkkäinen**: Agentit toimivat ennalta määritetyssä järjestyksessä kuin kokoonpanolinjalla. Yhden agentin tulosteesta tulee seuraavan agentin syöte.
  * **Samanaikainen**: Agentit työskentelevät rinnakkain tehtävän eri osien parissa, ja niiden tulokset yhdistetään lopuksi.
  * **Ehdollinen**: Työnkulku etenee eri reittejä agentin tulosteen perusteella, kuten if-then-else-lausekkeessa.

## 2\. Microsoft Agent Framework Workflow -arkkitehtuuri

Agent Frameworkin työnkulkujärjestelmä on edistynyt orkestrointikoneisto, joka on suunniteltu hallitsemaan monimutkaisia vuorovaikutuksia useiden agenttien välillä. Se perustuu graafipohjaiseen arkkitehtuuriin, jossa käytetään [Pregel-tyylistä suoritusmallia](https://kowshik.github.io/JPregel/pregel_paper.pdf) ja käsittely tapahtuu synkronoiduissa vaiheissa, joita kutsutaan ”supervaiheiksi”.

### Keskeiset komponentit

Arkkitehtuuri koostuu kolmesta pääosasta:

1.  **Suorittimet**: Nämä ovat käsittelyn perusyksiköitä. Esimerkeissämme `Agent` on suoritintyyppi. Kullakin suorittimella voi olla useita viestinkäsittelijöitä, jotka käynnistyvät automaattisesti vastaanotetun viestin tyypin perusteella.
2.  **Kaaret**: Nämä määrittävät reitin, jota viestit kulkevat suorittimien välillä. Kaarilla voi olla ehtoja, jotka mahdollistavat tietojen dynaamisen reitityksen työnkulkugraafin läpi.
3.  **Työnkulku**: Tämä komponentti orkestroi koko prosessin ja hallitsee suorittimia, kaaria sekä suorituksen yleistä kulkua. Se varmistaa, että viestit käsitellään oikeassa järjestyksessä ja lähettää tapahtumia havainnoitavuutta varten.

*Kaavio, joka havainnollistaa työnkulkujärjestelmän keskeisiä komponentteja.*

Tämä rakenne mahdollistaa vankkojen ja skaalautuvien sovellusten rakentamisen perusmallien avulla, kuten peräkkäiset ketjut, haarautuminen ja yhdistäminen rinnakkaiskäsittelyä varten sekä switch-case-logiikka ehdollisia työnkulkuja varten.

## 3\. Käytännön esimerkkejä ja koodin analysointia

Tutustutaan nyt siihen, miten eri työnkulkumalleja toteutetaan kehyksen avulla. Tarkastelemme kunkin esimerkin Python- ja .NET-koodia.

### Tapaus 1: Peräkkäinen perustyönkulku

Tämä on yksinkertaisin malli, jossa yhden agentin tuloste välitetään suoraan toiselle. Skenaariossamme hotellin `FrontDesk`-agentti tekee matkasuosituksen, jonka `Concierge`-agentti sitten tarkistaa.

*Kaavio peräkkäisestä FrontDesk -\> Concierge -työnkulusta.*

#### Skenaarion tausta

Matkailija pyytää suositusta Pariisissa.

1.  `FrontDesk`-agentti, joka on suunniteltu vastaamaan ytimekkäästi, ehdottaa Louvren taidemuseossa vierailua.
2.  `Concierge`-agentti, joka painottaa aitoja elämyksiä, saa tämän ehdotuksen. Se arvioi suosituksen ja antaa palautetta ehdottaen paikallisempaa ja vähemmän turistista vaihtoehtoa.

#### Python-toteutuksen analysointi

Python-esimerkissä määritämme ja luomme ensin kaksi agenttia, joille kummallekin annetaan omat ohjeensa.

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

Seuraavaksi `WorkflowBuilder`-komponenttia käytetään graafin muodostamiseen. `front_desk_agent` asetetaan aloituspisteeksi, ja sen tuloste yhdistetään kaarella `reviewer_agent`-komponenttiin.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

#### .NET (C\#) -toteutuksen analysointi

.NET-toteutus noudattaa hyvin samankaltaista logiikkaa. Ensin määritetään vakioita agenteille ja niiden ohjeille.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-agentit käyttävät samaa Microsoft Foundry -projektin mallipohjaista Responses-asiakasohjelmaa. `WorkflowBuilder` reitittää vastaanoton suosituksen tarkistajalle.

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

Työnkulku suoritetaan sitten käyttäjän viestillä, ja tulokset välitetään takaisin virtana.

### Tapaus 2: Monivaiheinen peräkkäinen työnkulku

Tämä malli laajentaa peräkkäistä perustyönkulkua ottamalla mukaan lisää agentteja. Se sopii erinomaisesti prosesseihin, joissa tarvitaan useita viimeistely- tai muokkausvaiheita.

#### Skenaarion tausta

Käyttäjä toimittaa kuvan olohuoneesta ja pyytää kalustetarjousta.

1.  **Myyntiagentti**: Tunnistaa kuvassa olevat huonekalut ja laatii niistä luettelon.
2.  **Hinta-agentti**: Saa luettelon tuotteista ja antaa yksityiskohtaisen hinnanerittelyn, joka sisältää edulliset, keskihintaiset ja premium-vaihtoehdot.
3.  **Tarjousagentti**: Saa hinnoitellun luettelon ja muotoilee sen viralliseksi Markdown-tarjousasiakirjaksi.

*Kaavio Myynti -\> Hinta -\> Tarjous -työnkulusta.*

#### Python-toteutuksen analysointi

Kolme agenttia määritetään, ja kullakin niistä on oma erikoistunut roolinsa. Työnkulku muodostetaan käyttämällä `add_edge`-komponenttia ketjun luomiseen: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Syöte on `ChatMessage`, joka sisältää sekä tekstiä että kuvan URI-osoitteen. Kehys välittää kunkin agentin tulosteen seuraavalle agentille ketjussa, kunnes lopullinen tarjous on luotu.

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

#### .NET (C\#) -toteutuksen analysointi

.NET-esimerkki vastaa Python-versiota. Kolme agenttia (`salesAgent`, `priceAgent`, `quoteAgent`) luodaan. `WorkflowBuilder` yhdistää ne peräkkäin.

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

Käyttäjän viesti muodostetaan niin, että se sisältää sekä kuvatiedot (tavuina) että tekstikehotteen. `InProcessExecution.RunStreamingAsync`-metodi käynnistää työnkulun, ja lopullinen tuloste tallennetaan virrasta.

### Tapaus 3: Samanaikainen työnkulku

Tätä mallia käytetään silloin, kun tehtävät voidaan suorittaa samanaikaisesti ajan säästämiseksi. Siinä viesti ”haarautuu” useille agenteille, minkä jälkeen niiden tulokset ”yhdistetään”.

#### Skenaarion tausta

Käyttäjä pyytää suunnittelemaan matkan Seattleen.

1.  **Jakelija (haarautuminen)**: Käyttäjän pyyntö lähetetään kahdelle agentille samanaikaisesti.
2.  **Tutkija-agentti**: Selvittää Seattlen nähtävyyksiä, säätä ja muita keskeisiä huomioitavia asioita joulukuussa tehtävää matkaa varten.
3.  **Suunnittelija-agentti**: Laatii itsenäisesti yksityiskohtaisen päiväkohtaisen matkaohjelman.
4.  **Kokoaja (yhdistäminen)**: Sekä tutkijan että suunnittelijan tulosteet kerätään ja esitetään yhdessä lopullisena tuloksena.

*Kaavio tutkijan ja suunnittelijan samanaikaisesta työnkulusta.*

#### Python-toteutuksen analysointi

Muistikirja käyttää `InputDispatcher`-suoritinta saman pyynnön lähettämiseen molemmille agenteille. `WorkflowBuilder` lähettää viestin molemmille ja määrittää molemmat agentit tulostesuorittimiksi:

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

Molemmat agentit saavat alkuperäisen pyynnön itsenäisesti. Suunnittelija laatii matkaohjelman kyseisen pyynnön perusteella; se ei voi käyttää tutkijan vastausta tässä graafissa. Merkitse työnkulun tulostetapahtumien virrasta kunkin vastauksen `event.executor_id`; valmistumisjärjestys voi vaihdella, joten vastausten sijainnin perusteella ei pidä tehdä päätelmiä.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jos suunnittelijan on käytettävä tutkijan tuloksia, käytä haarautumisen sijaan peräkkäistä kaarta:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Peräkkäinen graafi välittää tutkijan tulosteen suunnittelijalle ennen suunnittelijan suorittamista. Katso malli [peräkkäisen työnkulun esimerkistä](#case-2-multi-step-sequential-workflow).

#### .NET (C\#) -toteutuksen analysointi

.NETissä tämä malli edellyttää yksityiskohtaisempaa määrittelyä. Haarautumis- ja yhdistämislogiikan käsittelyä varten luodaan mukautetut suorittimet (`ConcurrentStartExecutor` ja `ConcurrentAggregationExecutor`).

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

`WorkflowBuilder` käyttää sitten `AddFanOutEdge`- ja `AddFanInBarrierEdge`-komponentteja graafin muodostamiseen näiden mukautettujen suorittimien ja agenttien avulla.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Tapaus 4: Ehdollinen työnkulku

Ehdollisissa työnkuluissa käytetään haarautumislogiikkaa, jonka avulla järjestelmä voi valita eri reittejä välitulosten perusteella.

#### Skenaarion tausta

Tämä työnkulku automatisoi teknisen opetusohjelman luomisen ja julkaisemisen.

1.  **Evankelista-agentti**: Kirjoittaa opetusohjelman luonnoksen annetun rungon ja URL-osoitteiden perusteella.
2.  **Sisällöntarkastaja-agentti**: Tarkistaa luonnoksen ja sen, ylittääkö sanamäärä 200 sanaa.
3.  **Ehdollinen haara**:
      * **Jos hyväksytty (`Yes`)**: Työnkulku jatkuu kohteeseen `Publisher-Agent`.
      * **Jos hylätty (`No`)**: Työnkulku pysähtyy ja tulostaa hylkäyksen syyn.
4.  **Julkaisija-agentti**: Jos luonnos hyväksytään, tämä agentti tallentaa sisällön Markdown-tiedostoon.

#### Python-toteutuksen analysointi

Tässä esimerkissä ehdollinen logiikka toteutetaan mukautetulla funktiolla, `select_targets`. Tämä funktio välitetään kohteelle `add_multi_selection_edge_group`, ja se ohjaa työnkulkua tarkastajan tulosteen `review_result`-kentän perusteella.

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

Mukautettuja suorittimia, kuten `to_reviewer_result`, käytetään agenttien JSON-tulosteen jäsentämiseen ja muuntamiseen vahvasti tyypitetyiksi objekteiksi, joita valintafunktio voi tarkastella.

#### .NET (C\#) -toteutuksen analysointi

.NETissä luonnostelija käyttää projektin Grounding with Bing Search -yhteyttä. Tarkastajan jäsennellystä vastauksesta muodostuu `ReviewResult`; tyypitetyt kaariehdot valitsevat Code Interpreter -julkaisijan tai tarkistusilmoituksen.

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

Vain `Yes` siirtyy kohteeseen `publishExecutor`; `No` lähettää syyn ja luonnoksen takaisin tarkistettavaksi. Tarkistussuoritin hylkää kaikki muut arvot.

## Yhteenveto

Microsoft Agent Framework Workflow tarjoaa vankan ja joustavan perustan monimutkaisten multiagenttijärjestelmien orkestrointiin. Graafipohjaisen arkkitehtuurinsa ja keskeisten komponenttiensa ansiosta kehittäjät voivat suunnitella ja toteuttaa kehittyneitä työnkulkuja sekä Pythonilla että .NETillä. Tarvitseepa sovelluksesi yksinkertaista peräkkäistä käsittelyä, rinnakkaista suorittamista tai dynaamista ehdollista logiikkaa, kehys tarjoaa työkalut tehokkaiden, skaalautuvien ja tyypiturvallisten tekoälyratkaisujen rakentamiseen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->