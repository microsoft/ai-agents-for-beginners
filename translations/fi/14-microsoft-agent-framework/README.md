# Tutustu Microsoft Agent Frameworkiin

![Agent Framework](../../../translated_images/fi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- Microsoft Agent Frameworkin ymmärtäminen: keskeiset ominaisuudet ja hyödyt  
- Microsoft Agent Frameworkin keskeisiin käsitteisiin tutustuminen
- MAF:n edistyneet mallit: työnkulut, väliohjelmistot ja muisti

## Oppimistavoitteet

Kun olet suorittanut tämän oppitunnin, osaat:

- rakentaa tuotantokäyttöön valmiita tekoälyagentteja Microsoft Agent Frameworkilla
- soveltaa Microsoft Agent Frameworkin keskeisiä ominaisuuksia agenttipohjaisiin käyttötapauksiisi
- käyttää edistyneitä malleja, kuten työnkulkuja, väliohjelmistoja ja havainnoitavuutta

## Koodiesimerkit 

Koodiesimerkkejä [Microsoft Agent Frameworkille (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) löytyy tästä repositoriosta hakemistosta `xx-python-agent-framework` ja `xx-dotnet-agent-framework` tiedostot.

## Microsoft Agent Frameworkin ymmärtäminen

![Yleiskatsaus Agent Frameworkiin](../../../translated_images/fi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsoftin yhtenäinen kehys tekoälyagenttien rakentamiseen. Se tarjoaa joustavuutta monenlaisiin agenttipohjaisiin käyttötapauksiin, joita esiintyy sekä tuotanto- että tutkimusympäristöissä, kuten:

- **Peräkkäinen agenttien orkestrointi** tilanteissa, joissa tarvitaan vaiheittaisia työnkulkuja.
- **Rinnakkainen orkestrointi** tilanteissa, joissa agenttien on suoritettava tehtäviä samanaikaisesti.
- **Ryhmäkeskustelun orkestrointi** tilanteissa, joissa agentit voivat tehdä yhteistyötä saman tehtävän parissa.
- **Tehtävän siirron orkestrointi** tilanteissa, joissa agentit siirtävät tehtävän toisilleen alitehtävien valmistuessa.
- **Magneettinen orkestrointi** tilanteissa, joissa hallinta-agentti luo ja muokkaa tehtäväluetteloa sekä koordinoi aliagentteja tehtävän suorittamiseksi.

Tekoälyagenttien tuotantokäyttöön viemiseksi MAF sisältää myös seuraavat ominaisuudet:

- **Havainnoitavuus** OpenTelemetryn avulla voidaan seurata tekoälyagentin kaikkia toimintoja, kuten työkalujen kutsumista, orkestrointivaiheita ja päättelyketjuja, sekä valvoa suorituskykyä Microsoft Foundry -koontinäyttöjen kautta.
- **Tietoturva** isännöimällä agentteja natiivisti Microsoft Foundryssa, joka sisältää tietoturvakontrolleja, kuten roolipohjaisen käyttöoikeuksien hallinnan, yksityisten tietojen käsittelyn ja sisäänrakennetun sisällön turvallisuuden.
- **Virheistä palautuminen** koska agenttien säikeet ja työnkulut voidaan keskeyttää, käynnistää uudelleen ja palauttaa virheistä, mikä mahdollistaa pitkään kestävät prosessit.
- **Hallinta** koska työnkulut tukevat ihmisen osallistumista ja tehtävät voidaan merkitä ihmisen hyväksyntää vaativiksi.

Microsoft Agent Framework keskittyy myös yhteentoimivuuteen seuraavasti:

- **Pilvipalveluriippumattomuus** - Agentit voivat toimia säilöissä, paikallisissa ympäristöissä ja useissa eri pilvipalveluissa.
- **Palveluntarjoajariippumattomuus** - Agentteja voi luoda haluamallasi SDK:lla, kuten Azure OpenAIlla ja OpenAIlla
- **Avoimien standardien integrointi** - Agentit voivat käyttää protokollia, kuten Agent-to-Agent-protokollaa(A2A) ja Model Context Protocol -protokollaa (MCP) muiden agenttien ja työkalujen löytämiseen ja käyttämiseen.
- **Laajennukset ja yhdistimet** - Yhteyksiä voidaan muodostaa data- ja muistipalveluihin, kuten Microsoft Fabriciin, SharePointiin, Pineconeen ja Qdrantiin.

Katsotaan, miten näitä ominaisuuksia sovelletaan joihinkin Microsoft Agent Frameworkin keskeisiin käsitteisiin.

Suorita Microsoft Agent Framework -koodiasi paikallisesti, ota se käyttöön Microsoft Foundryssa isännöitynä agenttina tai yhdistä se Foundry-kehoteagenttiin. Kehoteagenttia käytettäessä Foundry suorittaa agentin orkestroinnin; isännöityä agenttia käyttöön otettaessa koodisi vastaa orkestroinnista ja Foundry huolehtii isännöinnistä. Tutustu [Microsoft-agenttityypit yhdellä silmäyksellä, oppitunnilla 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) jotta voit erottaa kehysvalinnan suoritusaika- ja isännöintivalinnoista.

## Microsoft Agent Frameworkin keskeiset käsitteet

### Agentit

![Agent Framework](../../../translated_images/fi/agent-components.410a06daf87b4fef.webp)

**Agenttien luominen**

Agentti luodaan määrittämällä päättelypalvelu (LLM-palveluntarjoaja),
tekoälyagentin noudatettavat ohjeet ja sille määritetty `name`.
Asenna kurssin riippuvuudet ja määritä Microsoft Foundry -projektisi
käyttämällä [kurssin käyttöönotto-opasta](../00-course-setup/README.md) ennen kuin suoritat
nämä esimerkit.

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

Erillisen Azure OpenAI -päätepisteen käyttöohjeet ovat [oppitunnin 2 Azure OpenAI -esimerkissä](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework sisältää myös kaksi OpenAI-asiakasohjelmaa. Niiden ero on siinä, mitä
ohjelmointirajapintaa ne kutsuvat:

• **`OpenAIChatClient`**: Käyttää Responses APIa, uudempaa ohjelmointirajapintaa, jota tällä kurssilla käytetään agenteille ja työkaluille.

• **`OpenAIChatCompletionClient`**: Käyttää Chat Completions APIa, vanhempaa ”lähetä viestejä, saa viesti takaisin” -ohjelmointirajapintaa, jota monet nykyiset sovellukset yhä käyttävät.

Tällä kurssilla molemmat asiakasohjelmat muodostavat yhteyden Microsoft Foundryn mallin käyttöönottoon. Välitä niille
ja `azure_endpoint` sekä `credential`, käyttämällä `AZURE_OPENAI_ENDPOINT` ja
`AZURE_OPENAI_DEPLOYMENT` arvoja, jotka löytyvät [kurssin käyttöönotto-oppaasta](../00-course-setup/README.md):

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

Jos et ole varma, kumman valitsisit, valitse `OpenAIChatClient`. Arvo `model` on Foundry-käyttöönoton
nimi, joten siihen sovelletaan
[Foundry-mallien käytöstäpoistoaikataulua](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI:n aikataulun sijaan.

OpenAI-yhteensopivan Chat Completions -päätepisteen käyttöä varten määritä sen perus-URL-osoite ja malli.
Tämä [MiniMax](https://platform.minimaxi.com/) esimerkki edellyttää myös `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Etäagenttien käyttöön A2A-protokollalla tutustu [oppitunnin 11 A2A-esimerkissä](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agenttien suorittaminen**

Käytä `agent.run()` saadaksesi täydellisen vastauksen. Jos haluat vastaanottaa päivitykset niiden saapuessa,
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

Jokaisen agentin suorituksen asetuksilla voidaan mukauttaa esimerkiksi `max_tokens` agentin käyttämää `tools` agentin kutsuttavissa olevia työkaluja ja jopa `model` itse agentin käyttämää mallia.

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

ja myös agenttia suoritettaessa:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentti-istunnot**

Käytä `agent.create_session()` ja välitä sama istunto jokaiselle suoritukselle, jotta
keskustelun tila säilyy vuorojen välillä. Ilman istuntoa suoritettu ajo ei jaa kontekstia
myöhemmän ajon kanssa.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Voit sitten sarjoittaa istunnon myöhempää käyttöä varten:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agenttien väliohjelmistot**

Agentit ovat vuorovaikutuksessa työkalujen ja LLM-mallien kanssa käyttäjien tehtävien suorittamiseksi. Joissakin tilanteissa haluamme suorittaa tai seurata toimintoja näiden vuorovaikutusten välissä. Agenttien väliohjelmistojen avulla tämä onnistuu seuraavasti:

*Funktioväliohjelmisto*

Tämän väliohjelmiston avulla voimme suorittaa toiminnon agentin ja sen kutsuman funktio/työkalun välissä. Esimerkiksi funktion kutsua voi olla tarpeen kirjata lokiin.

Alla olevassa koodissa `next` määritetään, kutsutaanko seuraavaa väliohjelmistoa vai varsinaista funktiota.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Keskusteluväliohjelmisto*

Tämän väliohjelmiston avulla voimme suorittaa tai kirjata lokiin toiminnon agentin ja LLM-mallille lähetettävien pyyntöjen välissä.

Tämä sisältää tärkeitä tietoja, kuten `messages` tekoälypalveluun lähetettävät tiedot.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Agentin muisti**

Oppitunnilla [Agentin muisti](../13-agent-memory/README.md)näit, miksi muistilla on merkitystä:
sen ansiosta agentti muistaa, mitä kerroit sille, joten sinun ei tarvitse toistaa itseäsi.
Microsoft Agent Framework tarjoaa kolme muistin rakennuspalikkaa, joista jokainen
rakentuu edellisen päälle. Kaikkia kolmea ei tarvita heti. Aloita istunnoista ja
lisää muut, kun agenttisi tarvitsee niitä.

*Lyhytkestoinen muisti istuntojen avulla*

Yksi **istunto** sisältää yhden keskustelun historian. Ajattele sitä muistilehtiönä, jota agentti
pitää keskustelunne ajan. Tutustuit istuntoihin yllä olevassa Agentti-istunnot-osiossa:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Mitään ylimääräistä ei tarvitse määrittää. Agent Framework säilyttää viestit istunnossa
puolestasi sisäänrakennetun **historiapalveluntarjoajan avulla** (joka on viestejä lataava ja tallentava komponentti)
nimeltään `InMemoryHistoryProvider`. Tämä muistilehtiö säilyy vain ohjelman suorituksen ajan.

*Keskustelun tallentaminen myöhempää käyttöä varten*

Jos haluat jatkaa keskustelua sovelluksen uudelleenkäynnistyksen jälkeen, tallenna istunto ja lataa se uudelleen.
`to_dict()` muuntaa istunnon ja sen historian tallennettavaksi JSON-muotoiseksi dataksi:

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

Agentti voi vastata ”Lissabon”, koska palautetussa istunnossa ovat yhä aiemmat
viestit. Oikea sovellus tallentaisi yleensä kullekin käyttäjälle oman istunnon tietokantaan
paikallisen tiedoston sijaan.

*Pitkäkestoinen muisti kontekstipalveluntarjoajien avulla*

Joskus agentin pitäisi muistaa tosiasia useiden *eri* keskustelujen ajan, esimerkiksi
matkailijan suosikkipaikka. Tämän hoitaa **kontekstipalveluntarjoaja** . Se on pieni luokka, jossa on
kaksi koukkua, joita Agent Framework kutsuu jokaisella suorituskerralla:

• **`before_run`**: Suoritetaan ennen mallin kutsumista. Käytä tätä lisätäksesi agentin muistettavia asioita, kuten ”Tämä matkailija suosii ikkunapaikkaa”.

• **`after_run`**: Suoritetaan mallin vastauksen jälkeen. Käytä tätä uusien säilyttämisen arvoisten tietojen etsimiseen.

Tässä on yksinkertainen palveluntarjoaja, joka muistaa yhden tyyppisen mieltymyksen:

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

Käytä sitä välittämällä palveluntarjoaja `as_agent()` samalla `client` jonka loit tämän oppitunnin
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

Toinen suoritus aloittaa uuden istunnon, joten se ei näe ensimmäistä keskustelua. Agentti
ehdottaa silti ikkunapaikkaa, koska `before_run` lisäsi tallennetun mieltymyksen
ohjeisiinsa. Istunnot toimivat edelleen entiseen tapaan: Agent Framework lisää
sisäänrakennetun historiapalveluntarjoajan automaattisesti, ellet anna omaa palveluntarjoajaa.

Tämä esimerkki säilyttää kaikkien käyttäjien mieltymykset muistissa, mikä sopii oppimiseen.
Oikeassa sovelluksessa tallentaisit ne käyttäjäkohtaisesti tietokantaan. Valmiit muistipalvelut
liitetään samalla tavalla. Esimerkiksi valinnainen `agent-framework-mem0` paketti (esiversio
kirjoitushetkellä) tarjoaa `Mem0ContextProvider`, joka tallentaa muistot palveluun
[Mem0](../13-agent-memory/README.md#mem0).

**Agentin havainnoitavuus**

Havainnoitavuus on tärkeää luotettavien ja ylläpidettävien agenttipohjaisten järjestelmien rakentamisessa. MAF integroituu OpenTelemetryyn ja tarjoaa jäljitystietoja ja mittareita havainnoitavuuden parantamiseksi.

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

MAF tarjoaa ennalta määritettyjä työnkulkuja, joissa tehtävä suoritetaan vaiheittain ja tekoälyagentit toimivat näiden vaiheiden komponentteina.

Työnkulut koostuvat eri komponenteista, jotka mahdollistavat paremman ohjausvirran. Työnkulut mahdollistavat myös **moniagenttien orkestroinnin** ja **tarkistuspisteiden käytön** työnkulun tilojen tallentamiseksi.

Työnkulun keskeiset komponentit ovat:

**Suorittimet**

Suorittimet vastaanottavat syöteviestejä, suorittavat niille määritetyt tehtävät ja tuottavat sitten tulosviestin. Näin työnkulku etenee kohti laajemman tehtävän suorittamista. Suorittimet voivat olla tekoälyagentteja tai mukautettua logiikkaa.

**Reunat**

Reunoilla määritetään viestien kulku työnkulussa. Ne voivat olla seuraavanlaisia:

*Suorat reunat* - Yksinkertaiset yksi yhteen -yhteydet suorittimien välillä:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Ehdolliset reunat* - Aktivoituvat, kun tietty ehto täyttyy. Jos esimerkiksi hotellihuoneita ei ole saatavilla, suoritin voi ehdottaa muita vaihtoehtoja.

*Switch-case-reunat* - Ohjaavat viestejä eri suorittimille määritettyjen ehtojen perusteella. Jos esimerkiksi matkustusasiakkaalla on etuoikeutettu käyttöoikeus, hänen tehtävänsä käsitellään toisen työnkulun kautta.

*Hajautusreunat* - Lähettävät yhden viestin useille kohteille.

*Yhdistämisreunat* - Kokoavat useita viestejä eri suorittimilta ja lähettävät ne yhteen kohteeseen.

**Tapahtumat**

Tarkista `event.type` jokaisesta `WorkflowEvent` nähdäksesi, mitä tapahtui:

- `started` - Työnkulun suoritus alkaa
- `output` - Työnkulku tuottaa tuloksen kohteessa `event.data`
- `failed` - Työnkulku päättyy virheeseen
- `executor_invoked` - Suoritin aloittaa käsittelyn
- `executor_completed` - Suoritin päättää käsittelyn
- `request_info` - Suoritin pyytää syötettä. Käytä `event.request_id` vastauksen lähettämiseen.

## MAF:n edistyneet mallit

Yllä olevissa osioissa käsitellään Microsoft Agent Frameworkin keskeisiä käsitteitä. Kun rakennat monimutkaisempia agentteja, harkitse seuraavia edistyneitä malleja:

- **Väliohjelmistojen koostaminen**: Ketjuta useita väliohjelmistokäsittelijöitä (lokitusta, todentamista ja nopeusrajoituksia) funktio- ja keskusteluväliohjelmistojen avulla, jotta voit hallita agentin toimintaa tarkasti.
- **Työnkulun tarkistuspisteet**: Tallenna ja jatka pitkäkestoisia agenttiprosesseja työnkulkutapahtumien ja sarjoituksen avulla.
- **Dynaaminen työkalujen valinta**: Yhdistä työkalukuvausten RAG-haku MAF:n työkalujen rekisteröintiin, jotta kullekin kyselylle esitetään vain olennaiset työkalut.
- **Moniagenttinen tehtävän siirto**: Orkestroi erikoistuneiden agenttien välisiä tehtävänsiirtoja työnkulun reunoilla ja ehdollisella reitityksellä.

## LangChainin isännöinti / LangGraph-agentit Microsoft Foundryssa

Microsoft Agent Framework on **eri kehysten kanssa yhteentoimiva** — et ole rajoittunut MAF:llä kirjoitettuihin agentteihin. Jos sinulla on jo **LangChainilla** tai **LangGraphilla** rakennettu agentti, voit suorittaa sen **Microsoft Foundryn isännöimänä agenttina**, jolloin Foundry hallinnoi puolestasi suoritusympäristöä, istuntoja, skaalautuvuutta, identiteettiä ja protokollapäätteitä, samalla kun agenttisi logiikka pysyy LangGraphissa.

Tämä tehdään `langchain_azure_ai.agents.hosting`-paketilla, joka tuo käännetyn LangGraph-kaavion käytettäväksi samoissa protokollissa, joita Foundryn isännöimät agentit käyttävät.

**1. Asenna isännöinnin lisäosa:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting`-lisäosa asentaa Foundryn protokollakirjastot: `azure-ai-agentserver-responses` (OpenAI-yhteensopiva `/responses`-päätepiste) ja `azure-ai-agentserver-invocations` (yleinen `/invocations`-päätepiste).

**2. Valitse isännöintiprotokolla:**

| Protokolla | Isäntäluokka | Päätepiste | Käytä, kun |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Haluat OpenAI-yhteensopivan keskustelun, suoratoiston, vastaushistorian ja keskusteluketjutuksen — suositeltu oletus keskusteluagenteille. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Tarvitset mukautetun JSON-rakenteen, webhook-tyyppisen päätepisteen tai muuta kuin keskustelupohjaista käsittelyä. |

Koska **Responses API on Foundryn ensisijainen API agenttityyppiseen kehitykseen**, aloita useimpien agenttien kohdalla `ResponsesHostServer`-vaihtoehdolla.

**3. Määritä ympäristömuuttujat** (`az login` ensin, jotta `DefaultAzureCredential` voi todentaa käyttäjän):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kun agentti myöhemmin suoritetaan Foundryssa isännöitynä agenttina, alusta lisää `FOUNDRY_PROJECT_ENDPOINT`-muuttujan automaattisesti.

**4. Tuo LangGraph-agentti käytettäväksi Responses-protokollan kautta:**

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

Suorita se paikallisesti komennolla `python main.py` ja lähetä sitten Responses-pyyntö osoitteeseen `http://localhost:8088/responses`.

**Keskeiset toimintaperiaatteet:**

- **Keskustelut**: Asiakkaat jatkavat keskustelua välittämällä `previous_response_id`-arvon tai `conversation`-tunnuksen. Jos kaaviosi on käännetty LangGraph-tarkistuspisteen tallentajalla, Foundry liittää keskustelun tilan tarkistuspisteeseen (käytä tuotannossa pysyvää tarkistuspisteen tallentajaa; `MemorySaver` sopii paikalliseen testaukseen).
- **Ihminen mukana prosessissa**: Jos kaaviosi käyttää LangGraphin `interrupt()`-toimintoa, `ResponsesHostServer` tuo odottavan keskeytyksen näkyviin Responses-`function_call` / `mcp_approval_request`-kohteena, ja asiakkaat jatkavat vastaavalla `function_call_output` / `mcp_approval_response`-arvolla.
- **Ota käyttöön Foundryssa**: Tämä paikallinen `ResponsesHostServer`-esimerkki ei yksinään ole Foundry-käyttöönoton mallipohja. Varsinaista käyttöönottoa varten noudata ajantasaista [isännöidyn agentin pika-aloitusopasta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), valitse siitä LangChain/LangGraph-polku ja käytä ylläpidettyä [Foundryn isännöidyn agentin esimerkkiä](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Käyttöönotto edellyttää **Foundry Project Manager** -roolia ja muita projektin ennakkovaatimuksia; tutustu mallipohjaan ennen resurssien luomista.

Tämän esimerkin suoritettava paikallinen versio löytyy tiedostosta [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Koko LangGraph-isännöinnin läpikäynti, mukaan lukien Invocations-protokolla, mukautetut pyyntörakenteet ja vianmääritys, löytyy oppaasta [LangGraph-agenttien isännöinti Foundryn isännöiminä agentteina](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodiesimerkit 

Microsoft Agent Frameworkin koodiesimerkit löytyvät tästä repositoriosta tiedostoista `xx-python-agent-framework` ja `xx-dotnet-agent-framework`.

## Onko sinulla lisää kysymyksiä Microsoft Agent Frameworkista?

Liity [Microsoft Foundry Discord -palvelimelle](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan päivystystunneille ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.
## Edellinen oppitunti

[Tekoälyagenttien muisti](../13-agent-memory/README.md)

## Seuraava oppitunti

[Tietokonetta käyttävien agenttien rakentaminen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->