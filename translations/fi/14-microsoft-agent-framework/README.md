# Tutustu Microsoft Agent Frameworkiin

![Agent Framework](../../../translated_images/fi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- Microsoft Agent Frameworkin ymmärtäminen: tärkeimmät ominaisuudet ja hyödyt  
- Microsoft Agent Frameworkin keskeisiin käsitteisiin tutustuminen
- MAF:n edistyneet käyttötavat: työnkulut, väliohjelmistot ja muisti

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Rakentaa tuotantokäyttöön valmiita tekoälyagentteja Microsoft Agent Frameworkin avulla
- Soveltaa Microsoft Agent Frameworkin keskeisiä ominaisuuksia agenttikäyttötapauksiisi
- Käyttää edistyneitä malleja, kuten työnkulkuja, väliohjelmistoja ja havainnoitavuutta

## Koodiesimerkit 

Koodiesimerkit [Microsoft Agent Frameworkille (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) löytyvät tästä repositoriosta hakemistosta `xx-python-agent-framework` ja `xx-dotnet-agent-framework` tiedostoista.

## Microsoft Agent Frameworkin ymmärtäminen

![Yleiskatsaus Agent Frameworkiin](../../../translated_images/fi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsoftin yhtenäinen kehys tekoälyagenttien rakentamiseen. Se tarjoaa joustavuutta monenlaisiin agenttikäyttötapauksiin, joita esiintyy sekä tuotanto- että tutkimusympäristöissä, kuten:

- **Peräkkäinen agenttien orkestrointi** tilanteissa, joissa tarvitaan vaiheittaisia työnkulkuja.
- **Rinnakkainen orkestrointi** tilanteissa, joissa agenttien on suoritettava tehtäviä samanaikaisesti.
- **Ryhmäkeskustelun orkestrointi** tilanteissa, joissa agentit voivat tehdä yhteistyötä saman tehtävän parissa.
- **Tehtävänsiirto-orkestrointi** tilanteissa, joissa agentit siirtävät tehtävän toisilleen alitehtävien valmistuessa.
- **Magneettinen orkestrointi** tilanteissa, joissa johtaja-agentti luo ja muokkaa tehtäväluetteloa ja koordinoi aliagentteja tehtävän suorittamiseksi.

Tekoälyagenttien tuotantokäyttöön MAF sisältää myös seuraavia ominaisuuksia:

- **Havainnoitavuus** OpenTelemetryn avulla voidaan seurata tekoälyagentin jokaista toimintoa, kuten työkalujen kutsumista, orkestroinnin vaiheita ja päättelyvirtoja, sekä valvoa suorituskykyä Microsoft Foundry -koontinäyttöjen kautta.
- **Tietoturva** isännöimällä agentteja suoraan Microsoft Foundryssa, joka sisältää tietoturvakontrolleja, kuten roolipohjaisen käytönhallinnan, yksityisten tietojen käsittelyn ja sisäänrakennetun sisällön turvallisuuden.
- **Vikasietoisuus** koska agenttien istunnot ja työnkulut voidaan keskeyttää, niitä voidaan jatkaa ja virheistä palautua, mikä mahdollistaa pitkäkestoiset prosessit.
- **Hallinta** koska ihminen voi osallistua työnkulkuun ja tehtävät voidaan merkitä ihmisen hyväksyntää vaativiksi.

Microsoft Agent Framework pyrkii myös yhteentoimivuuteen seuraavilla tavoilla:

- **Pilvipalveluriippumattomuus** - Agentteja voidaan suorittaa säilöissä, paikallisissa ympäristöissä ja useissa eri pilvipalveluissa.
- **Palveluntarjoajariippumattomuus** - Agentteja voidaan luoda haluamallasi SDK:lla, kuten Azure OpenAIlla ja OpenAI:lla.
- **Avoimien standardien integrointi** - Agentit voivat hyödyntää protokollia, kuten Agent-to-Agent-protokollaa(A2A) ja Model Context Protocol -protokollaa (MCP) muiden agenttien ja työkalujen löytämiseen ja käyttämiseen.
- **Laajennukset ja liittimet** - Yhteyksiä voidaan muodostaa tieto- ja muistipalveluihin, kuten Microsoft Fabriciin, SharePointiin, Pineconeen ja Qdrantiin.

Katsotaan, miten näitä ominaisuuksia sovelletaan joihinkin Microsoft Agent Frameworkin keskeisiin käsitteisiin.

Suorita Microsoft Agent Framework -koodiasi paikallisesti, ota se käyttöön isännöitynä agenttina Microsoft Foundryssa tai yhdistä se Foundry-kehoteagenttiin. Kehoteagenttia käytettäessä Foundry suorittaa agentin orkestroinnin; isännöidyn agentin käyttöönotossa koodisi vastaa orkestroinnista ja Foundry huolehtii isännöinnistä. Tutustu ohjeeseen [Microsoftin agenttityypit yhdellä silmäyksellä oppitunnilla 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) jotta voit erottaa kehysvalinnan suoritusympäristöä ja isännöintiä koskevista valinnoista.

## Microsoft Agent Frameworkin keskeiset käsitteet

### Agentit

![Agent Framework](../../../translated_images/fi/agent-components.410a06daf87b4fef.webp)

**Agenttien luominen**

Agentti luodaan määrittämällä päättelypalvelu (LLM-palveluntarjoaja), tekoälyagentin noudatettavat
ohjeet sekä määritetty `name`.
Asenna kurssin riippuvuudet ja määritä Microsoft Foundry -projektisi
käyttämällä [kurssin asennusopasta](../00-course-setup/README.md) ennen esimerkkien
suorittamista.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Jos käytössäsi on erillinen Azure OpenAI -päätepiste, katso [oppitunnin 2 Azure OpenAI -esimerkki](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework sisältää myös kaksi OpenAI-asiakasohjelmaa. Ne eroavat toisistaan siinä, mitä
rajapintaa ne kutsuvat:

• **`OpenAIChatClient`**: Käyttää Responses APIa, uudempaa rajapintaa, jota tällä kurssilla käytetään agenteille ja työkaluille.

• **`OpenAIChatCompletionClient`**: Käyttää Chat Completions APIa, vanhempaa ”lähetä viestejä, vastaanota viesti” -rajapintaa, jota monet nykyiset sovellukset käyttävät edelleen.

Tällä kurssilla molemmat asiakasohjelmat muodostavat yhteyden Microsoft Foundryn mallin käyttöönottoon. Välitä niille
arvot `azure_endpoint` ja `credential`, käyttäen `AZURE_OPENAI_ENDPOINT` ja
`AZURE_OPENAI_DEPLOYMENT` arvoja, jotka löytyvät [kurssin asennusoppaasta](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Jos et ole varma, kumman valitsisit, valitse `OpenAIChatClient`. `model` Arvo
on Foundry-käyttöönoton
[nimi, joten siihen sovelletaan Foundryn mallien käytöstä poistamisen aikataulua](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI:n aikataulun sijaan.

Jos käytössäsi on OpenAI-yhteensopiva Chat Completions -päätepiste, määritä sen perus-URL-osoite ja malli.
Tämä [MiniMax-](https://platform.minimaxi.com/) esimerkki edellyttää myös `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Jos käytät A2A-protokollaa käyttäviä etäagentteja, katso [oppitunnin 11 A2A-esimerkki](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agenttien suorittaminen**

Käytä `agent.run()` täydellisen vastauksen saamiseen. Jos haluat vastaanottaa päivityksiä niiden saapuessa,
käy läpi `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Jokaisella agentin suorituskerralla voi olla myös asetuksia, joilla mukautetaan esimerkiksi agentin käyttämää `max_tokens` mallia, `tools` agentin kutsuttavissa olevia työkaluja ja jopa agentin käyttämää `model` itseään.

Tästä on hyötyä tilanteissa, joissa käyttäjän tehtävän suorittamiseen tarvitaan tiettyjä malleja tai työkaluja.

**Työkalut**

Työkalut voidaan määrittää agenttia luotaessa:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

tai agenttia suoritettaessa:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentti-istunnot**

Käytä `agent.create_session()` ja välitä sama istunto jokaiselle suorituskerralle, jotta keskustelun tila säilyy vuorojen välillä.
Ilman istuntoa suoritettu ajo ei jaa kontekstia
myöhempien ajojen kanssa.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Voit sitten sarjoittaa istunnon ja tallentaa sen myöhempää käyttöä varten:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentin väliohjelmistot**

Agentit ovat vuorovaikutuksessa työkalujen ja LLM-mallien kanssa suorittaakseen käyttäjien tehtäviä. Tietyissä tilanteissa haluamme suorittaa toimintoja tai seurata vuorovaikutusta näiden tapahtumien välillä. Agentin väliohjelmistot mahdollistavat tämän seuraavilla tavoilla:

*Funktioiden väliohjelmistot*

Tämän väliohjelmiston avulla voimme suorittaa toiminnon agentin ja sen kutsuman funktiotyökalun välissä./Sitä voidaan käyttää esimerkiksi funktiokutsujen kirjaamiseen.

Alla olevassa koodissa `next` määritetään, kutsutaanko seuraavaa väliohjelmistoa vai varsinaista funktiota.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Keskustelun väliohjelmistot*

Tämän väliohjelmiston avulla voimme suorittaa tai kirjata toiminnon agentin ja LLM:lle lähetettävien pyyntöjen välillä.

Tämä sisältää tärkeitä tietoja, kuten `messages` tekoälypalveluun lähetettävät tiedot.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Agentin muisti**

Opit [Agentin muisti -oppitunnilla](../13-agent-memory/README.md)miksi muistilla on merkitystä:
sen avulla agentti muistaa, mitä olet kertonut sille, joten sinun ei tarvitse toistaa itseäsi.
Microsoft Agent Framework tarjoaa muistin toteuttamiseen kolme rakennuspalikkaa, joista kukin
perustuu edelliseen. Kaikkia kolmea ei tarvita kerralla. Aloita istunnoista ja
lisää muita, kun agenttisi tarvitsee niitä.

*Lyhytaikainen muisti istuntojen avulla*

Yksi **istunto** sisältää yhden keskustelun historian. Ajattele sitä muistilehtiönä, jota agentti
käyttää keskustelun aikana. Istuntoihin tutustuttiin jo yllä olevassa Agentti-istunnot-osiossa:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Mitään ylimääräistä ei tarvitse määrittää. Agent Framework säilyttää viestit istunnossa
puolestasi sisäänrakennetun **historiapalveluntarjoajan avulla,** (eli komponentin, joka lataa ja tallentaa viestejä)
nimeltä `InMemoryHistoryProvider`. Tämä muistilehtiö säilyy vain ohjelman suorituksen ajan.

*Keskustelun tallentaminen myöhempää käyttöä varten*

Jatka keskustelua sovelluksen uudelleenkäynnistyksen jälkeen tallentamalla istunto ja lataamalla se uudelleen.
`to_dict()` muuntaa istunnon historia mukaan lukien tavalliseksi dataksi, jonka voit tallentaa JSON-muodossa:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Agentti voi vastata ”Lissabon”, koska palautettu istunto sisältää edelleen aiemmat
viestit. Oikea sovellus tallentaisi yleensä kunkin käyttäjän istunnon tietokantaan
paikallisen tiedoston sijaan.

*Pitkäaikainen muisti kontekstipalveluntarjoajien avulla*

Joskus agentin pitäisi muistaa jokin tieto eri *välisten* keskustelujen yli, kuten
matkustajan suosikkipaikka. Tämän hoitaa **kontekstipalveluntarjoaja** . Se on pieni luokka, jossa on
kaksi koukkua, joita Agent Framework kutsuu jokaisella suorituskerralla:

• **`before_run`**: Suoritetaan ennen mallin kutsumista. Lisää sen avulla tiedot, jotka agentin pitäisi muistaa, kuten ”Tämä matkustaja pitää ikkunapaikasta”.

• **`after_run`**: Suoritetaan mallin vastauksen jälkeen. Sen avulla voidaan tunnistaa uudet muistamisen arvoiset tiedot.

Tässä on yksinkertainen palveluntarjoaja, joka muistaa yhdenlaisia mieltymyksiä:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Ota se käyttöön välittämällä palveluntarjoaja `as_agent()` kutsuun ja käyttämällä samaa `client` jonka loit tämän oppitunnin
alussa:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Toinen suoritus alkaa uudessa istunnossa, joten se ei näe ensimmäistä keskustelua. Silti
agentti ehdottaa ikkunapaikkaa, koska `before_run` lisäsi tallennetun mieltymyksen
ohjeisiinsa. Istunnot toimivat kuten ennenkin: Agent Framework lisää automaattisesti
sisäänrakennetun historiapalveluntarjoajansa, ellet määritä omaa palveluntarjoajaa.

Tässä esimerkissä mieltymykset tallennetaan kaikkien käyttäjien yhteiseen muistiin, mikä sopii oppimiseen.
Oikeassa sovelluksessa ne tallennettaisiin käyttäjäkohtaisesti tietokantaan. Valmiit muistipalvelut liitetään
samalla tavalla. Esimerkiksi valinnainen `agent-framework-mem0` paketti (esijulkaisuversio
tämän tekstin kirjoitushetkellä) tarjoaa `Mem0ContextProvider`, joka tallentaa muistot
[Mem0-palveluun](../13-agent-memory/README.md#mem0).

**Agentin havainnoitavuus**

Havainnoitavuus on tärkeää luotettavien ja ylläpidettävien agenttijärjestelmien rakentamisessa. MAF integroituu OpenTelemetryyn ja tarjoaa jäljitystietoja ja mittareita havainnoitavuuden parantamiseksi.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Työnkulut

MAF tarjoaa ennalta määritettyjä työnkulkuja, jotka koostuvat tehtävän suorittamisen vaiheista ja joissa tekoälyagentit ovat mukana näiden vaiheiden komponentteina.

Työnkulut koostuvat erilaisista komponenteista, jotka mahdollistavat paremman ohjausvirran. Työnkulut tukevat myös **moniagenttiorkestrointia** ja **tarkistuspisteiden tallentamista** työnkulun tilojen tallentamiseksi.

Työnkulun keskeiset komponentit ovat:

**Suorittajat**

Suorittajat vastaanottavat syöteviestejä, suorittavat niille määritetyt tehtävät ja tuottavat sitten tulosviestin. Näin työnkulku etenee kohti laajemman tehtävän valmistumista. Suorittaja voi olla tekoälyagentti tai mukautettua logiikkaa.

**Reunat**

Reunoilla määritetään viestien kulku työnkulussa. Reunat voivat olla:

*Suorat reunat* - Yksinkertaisia kahden suorittajan välisiä yhteyksiä:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Ehdolliset reunat* - Aktivoituvat, kun tietty ehto täyttyy. Jos esimerkiksi hotellihuoneita ei ole saatavilla, suorittaja voi ehdottaa muita vaihtoehtoja.

*Switch-case-reunat* - Reitittävät viestit eri suorittajille määritettyjen ehtojen perusteella. Esimerkiksi etuoikeutettujen matkustusasiakkaiden tehtävät voidaan käsitellä toisessa työnkulussa.

*Hajautusreunat* - Lähettävät yhden viestin useisiin kohteisiin.

*Yhdistämisreunat* - Kokoavat useita viestejä eri suorittajilta ja lähettävät ne yhteen kohteeseen.

**Tapahtumat**

Työnkulkujen havainnoitavuuden parantamiseksi MAF tarjoaa suorituksen aikana valmiita tapahtumia, kuten:

- `WorkflowStartedEvent`  - Työnkulun suoritus alkaa
- `WorkflowOutputEvent` - Työnkulku tuottaa tuloksen
- `WorkflowErrorEvent` - Työnkulussa tapahtuu virhe
- `ExecutorInvokeEvent`  - Suorittaja aloittaa käsittelyn
- `ExecutorCompleteEvent`  - Suorittaja päättää käsittelyn
- `RequestInfoEvent` - Pyyntö lähetetään

## MAF:n edistyneet käyttötavat

Yllä olevissa osioissa käsiteltiin Microsoft Agent Frameworkin keskeisiä käsitteitä. Kun rakennat monimutkaisempia agentteja, harkitse seuraavia edistyneitä käyttötapoja:

- **Väliohjelmistojen ketjuttaminen**: Ketjuta useita väliohjelmistokäsittelijöitä (lokitusta, todennusta ja pyyntönopeuden rajoitusta) käyttämällä funktio- ja keskusteluväliohjelmistoja agentin toiminnan tarkkaan hallintaan.
- **Työnkulun tarkistuspisteet**: Tallenna ja jatka pitkäkestoisia agenttiprosesseja työnkulun tapahtumien ja sarjoituksen avulla.
- **Työkalujen dynaaminen valinta**: Yhdistä työkalukuvausten RAG-haku MAF:n työkalujen rekisteröintiin, jotta kullekin kyselylle tarjotaan vain olennaiset työkalut.
- **Moniagenttinen tehtävänsiirto**: Orkestroi erikoistuneiden agenttien välisiä tehtävänsiirtoja käyttämällä työnkulun reunoja ja ehdollista reititystä.

## LangChain-agenttien isännöinti / LangGraph-agentit Microsoft Foundryssa

Microsoft Agent Framework on **kehysten kanssa yhteentoimiva** — sinun ei tarvitse rajoittua MAF:llä kirjoitettuihin agentteihin. Jos sinulla on jo agentti, joka on rakennettu **LangChain** tai **LangGraph**, voit suorittaa sen **Microsoft Foundry -isännöitynä agenttina** jolloin Foundry hallinnoi puolestasi suoritusympäristöä, istuntoja, skaalausta, identiteettiä ja protokollien päätepisteitä, samalla kun agenttisi logiikka pysyy LangGraphissa.

Tämä tehdään `langchain_azure_ai.agents.hosting` paketilla, joka tuo käännetyn LangGraph-kaavion saataville samoilla protokollilla, joita Foundryn isännöidyt agentit käyttävät.

**1. Asenna isännöintilisäosa:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tämä `hosting` lisäosa asentaa Foundryn protokollakirjastot: `azure-ai-agentserver-responses` (OpenAI-yhteensopivan `/responses` päätepisteen) ja `azure-ai-agentserver-invocations` (yleisen `/invocations` päätepisteen).

**2. Valitse isännöintiprotokolla:**

| Protokolla | Isäntäluokka | Päätepiste | Käyttötarkoitus |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Haluat OpenAI-yhteensopivan keskustelun, suoratoiston, vastaushistorian ja keskusteluketjutuksen — suositeltu oletus keskusteluagenteille. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Tarvitset mukautetun JSON-rakenteen, webhook-tyyppisen päätepisteen tai muuta kuin keskustelupohjaista käsittelyä. |

Koska **Responses API on Foundryn ensisijainen API agenttien kehittämiseen**, aloita käyttämällä `ResponsesHostServer` useimpien agenttien kanssa.

**3. Määritä ympäristömuuttujat** (`az login` ensin, jotta `DefaultAzureCredential` voi todentaa):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kun agentti myöhemmin suoritetaan isännöitynä agenttina Foundryssa, alusta lisää `FOUNDRY_PROJECT_ENDPOINT` automaattisesti.

**4. Aseta LangGraph-agentti saataville Responses-protokollan kautta:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Suorita se paikallisesti komennolla `python main.py`, ja lähetä sitten Responses-pyyntö osoitteeseen `http://localhost:8088/responses`.

**Keskeiset toimintaperiaatteet:**

- **Keskustelut**: Asiakkaat jatkavat keskustelua välittämällä `previous_response_id` tai `conversation` tunnuksen. Jos kaaviosi on käännetty LangGraph-tarkistuspisteiden tallentajan kanssa, Foundry yhdistää keskustelutilan tarkistuspisteeseen (käytä tuotantoympäristössä pysyvää tarkistuspisteiden tallentajaa; `MemorySaver` riittää paikalliseen testaukseen).
- **Ihminen mukana prosessissa**: Jos kaaviosi käyttää LangGraphin `interrupt()`, `ResponsesHostServer` tuo odottavan keskeytyksen näkyviin Responses- `function_call` / `mcp_approval_request` kohteena, ja asiakkaat jatkavat toimintaa vastaavalla `function_call_output` / `mcp_approval_response`.
- **Ota käyttöön Foundryssa**: Tämä paikallinen `ResponsesHostServer` esimerkki ei yksinään ole Foundryn käyttöönottomalli. Varsinaista käyttöönottoa varten noudata ajantasaista [isännöidyn agentin pika-aloitusopasta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)LangGraph-polku ja käytä ylläpidettyä/LangGraph-polkua ja käytä ylläpidettyä [Foundryn isännöityjen agenttien esimerkkiä](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Käyttöönotto edellyttää **Foundry Project Manager** -roolia sekä muita projektin ennakkovaatimuksia; tutustu malliin ennen resurssien käyttöönottoa.

Tämän esimerkin paikallisesti suoritettava versio löytyy hakemistosta [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Koko LangGraph-isännöintiohje, joka kattaa myös Invocations-protokollan, mukautetut pyyntörakenteet ja vianmäärityksen, löytyy kohdasta [LangGraph-agenttien isännöinti Foundryn isännöityinä agentteina](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodiesimerkit 

Microsoft Agent Frameworkin koodiesimerkkejä löytyy tästä repositoriosta hakemistosta `xx-python-agent-framework` ja `xx-dotnet-agent-framework` tiedostot.

## Onko sinulla lisää kysymyksiä Microsoft Agent Frameworkista?

Liity [Microsoft Foundry Discord -palvelimeen](https://discord.com/invite/ATgtXmAS5D) tavataksesi muita oppijoita, osallistuaksesi päivystystunneille ja saadaksesi vastauksia tekoälyagentteja koskeviin kysymyksiisi.
## Edellinen oppitunti

[Tekoälyagenttien muisti](../13-agent-memory/README.md)

## Seuraava oppitunti

[Tietokonetta käyttäviä agentteja rakentamassa (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->