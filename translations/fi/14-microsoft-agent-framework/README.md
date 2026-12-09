# Microsoft Agent Frameworkin tutkiminen

![Agent Framework](../../../translated_images/fi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Microsoft Agent Frameworkin ymmärtäminen: tärkeimmät ominaisuudet ja hyödyt  
- Microsoft Agent Frameworkin tärkeimpien käsitteiden tutkiminen
- Edistyneet MAF-mallit: työnkulut, väliohjelmistot ja muisti

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Rakentaa tuotantovalmiita tekoälyagentteja Microsoft Agent Frameworkin avulla
- Soveltaa Microsoft Agent Frameworkin keskeisiä ominaisuuksia agenttipohjaisiin käyttötapauksiisi
- Käyttää edistyneitä malleja, kuten työnkulkuja, väliohjelmistoja ja havainnoitavuutta

## Koodiesimerkit 

[Microsoft Agent Frameworkin (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) koodiesimerkit löytyvät tästä repositoriosta tiedostoista `xx-python-agent-framework` ja `xx-dotnet-agent-framework`.

## Microsoft Agent Frameworkin ymmärtäminen

![Framework Intro](../../../translated_images/fi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsoftin yhtenäinen kehys tekoälyagenttien rakentamiseen. Se tarjoaa joustavuutta monenlaisiin agenttipohjaisiin käyttötapauksiin, joita esiintyy sekä tuotanto- että tutkimusympäristöissä, kuten:

- **Peräkkäinen agenttien orkestrointi** tilanteissa, joissa tarvitaan vaiheittaisia työnkulkuja.
- **Samanaikainen orkestrointi** tilanteissa, joissa agenttien on suoritettava tehtäviä samanaikaisesti.
- **Ryhmäkeskustelun orkestrointi** tilanteissa, joissa agentit voivat tehdä yhteistyötä saman tehtävän parissa.
- **Luovutusorkestrointi** tilanteissa, joissa agentit luovuttavat tehtävän toisilleen alitehtävien valmistuessa.
- **Magneettinen orkestrointi** tilanteissa, joissa hallinta-agentti luo ja muokkaa tehtäväluetteloa sekä koordinoi aliagenttien toimintaa tehtävän suorittamiseksi.

Tekoälyagenttien tuottamiseksi tuotantokäyttöön MAF sisältää myös seuraavat ominaisuudet:

- **Havainnoitavuus** OpenTelemetryn avulla. Tällöin tekoälyagentin kaikkia toimintoja, kuten työkalukutsuja, orkestrointivaiheita, päättelyketjuja ja suorituskyvyn seurantaa, voidaan tarkastella Microsoft Foundryn koontinäytöissä.
- **Tietoturva**: Agentit voidaan isännöidä natiivisti Microsoft Foundryssä, joka sisältää tietoturvakontrolleja, kuten roolipohjaisen käyttöoikeuksien hallinnan, yksityisten tietojen käsittelyn ja sisäänrakennetun sisällön turvallisuuden.
- **Vikasietoisuus**: Agenttisäikeet ja työnkulut voidaan keskeyttää, käynnistää uudelleen ja palauttaa virheistä, mikä mahdollistaa pitkäkestoisemmat prosessit.
- **Hallinta**: Ihminen voi osallistua työnkulkuihin, joissa tehtävät merkitään ihmisen hyväksyntää vaativiksi.

Microsoft Agent Framework keskittyy myös yhteentoimivuuteen seuraavasti:

- **Pilviriippumattomuus** - Agentit voivat toimia säilöissä, paikallisissa ympäristöissä ja useissa eri pilvipalveluissa.
- **Palveluntarjoajariippumattomuus** - Agentteja voidaan luoda haluamallasi SDK:lla, kuten Azure OpenAIlla ja OpenAIlla
- **Avoimien standardien integrointi** - Agentit voivat käyttää protokollia, kuten Agent-to-Agent(A2A) ja Model Context Protocol (MCP), löytääkseen ja käyttääkseen muita agentteja ja työkaluja.
- **Laajennukset ja yhdistimet** - Yhteyksiä voidaan muodostaa tieto- ja muistipalveluihin, kuten Microsoft Fabriciin, SharePointiin, Pineconeen ja Qdrantiin.

Tarkastellaan, miten näitä ominaisuuksia sovelletaan joihinkin Microsoft Agent Frameworkin keskeisiin käsitteisiin.

Suorita Microsoft Agent Framework -koodiasi paikallisesti, ota se käyttöön Microsoft Foundryssä isännöitynä agenttina tai yhdistä se Foundry-kehoteagenttiin. Kehoteagenttia käytettäessä Foundry suorittaa kyseisen agentin orkestroinnin; isännöidyn agentin käyttöönotossa taas koodisi vastaa orkestroinnista ja Foundry huolehtii isännöinnistä. Lue [Microsoft-agenttityypit yhdellä silmäyksellä oppitunnissa 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), jotta voit erottaa kehysvalintasi suoritusympäristöä ja isännöintiä koskevista valinnoista.

## Microsoft Agent Frameworkin keskeiset käsitteet

### Agentit

![Agent Framework](../../../translated_images/fi/agent-components.410a06daf87b4fef.webp)

**Agenttien luominen**

Agentti luodaan määrittämällä päättelypalvelu (LLM-palveluntarjoaja),
tekoälyagentin noudatettavat ohjeet ja sille määritetty `name`.
Asenna kurssin riippuvuudet ja määritä Microsoft Foundry -projektisi
[kurssin asennusoppaan](../00-course-setup/README.md) avulla ennen
näiden esimerkkien suorittamista.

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

Katso itsenäisen Azure OpenAI -päätepisteen käyttöä varten [oppitunnin 2 Azure OpenAI -esimerkki](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jos käytät myös OpenAIta, määritä ympäristössäsi `OPENAI_API_KEY`. `OpenAIChatClient`
käyttää Responses-rajapintaa ja `OpenAIChatCompletionClient` käyttää Chat Completions -rajapintaa.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Määritä OpenAI-yhteensopivan Chat Completions -päätepisteen perus-URL-osoite ja malli.
Tämä [MiniMax](https://platform.minimaxi.com/)-esimerkki edellyttää myös määritystä `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A-protokollaa käyttävien etäagenttien esimerkki löytyy [oppitunnin 11 A2A-esimerkistä](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agenttien suorittaminen**

Käytä `agent.run()` saadaksesi täydellisen vastauksen. Voit vastaanottaa päivityksiä sitä mukaa kuin niitä saapuu
käymällä läpi `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Jokaiselle agentin suorituskerralle voi myös määrittää asetuksia esimerkiksi seuraaville parametreille: agentin käyttämä `max_tokens`, agentin kutsuttavissa oleva `tools` ja jopa itse agentin käyttämä `model`.

Tämä on hyödyllistä silloin, kun käyttäjän tehtävän suorittamiseen tarvitaan tiettyjä malleja tai työkaluja.

**Työkalut**

Työkaluja voidaan määrittää sekä agenttia määritettäessä:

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

että myös agenttia suoritettaessa:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentti-istunnot**

Käytä `agent.create_session()` ja välitä sama istunto jokaiselle suorituskerralle, jotta
keskustelun tila säilyy vuorojen välillä. Istuntoa käyttämätön suoritus ei jaa kontekstia
myöhempien suoritusten kanssa.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Voit sitten sarjoittaa istunnon tallentaaksesi sen myöhempää käyttöä varten:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agenttien väliohjelmistot**

Agentit käyttävät työkaluja ja LLM-malleja käyttäjien tehtävien suorittamiseen. Joissakin tilanteissa haluamme suorittaa tai seurata toimintoja näiden vuorovaikutusten välissä. Agenttien väliohjelmistot mahdollistavat tämän seuraavasti:

*Funktioväliohjelmisto*

Tämän väliohjelmiston avulla voimme suorittaa toiminnon agentin ja sen kutsuman funktion/työkalun välissä. Esimerkiksi funktiokutsujen lokitietojen kirjaaminen on yksi käyttötapa.

Alla olevassa koodissa `next` määrittää, kutsutaanko seuraavaa väliohjelmistoa vai varsinaista funktiota.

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

*Keskusteluväliohjelmisto*

Tämän väliohjelmiston avulla voimme suorittaa toiminnon tai kirjata sen lokiin agentin ja LLM:lle lähetettävien pyyntöjen välissä.

Se sisältää tärkeitä tietoja, kuten tekoälypalveluun lähetettävän `messages`.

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

**Agenttimuisti**

Kuten `Agentic Memory`-oppitunnissa käsiteltiin, muisti on tärkeä osa agentin toimintaa eri konteksteissa. MAF tarjoaa useita erilaisia muistityyppejä:

*Muistissa säilytettävä tallennus*

Tämä muisti tallennetaan istuntoihin sovelluksen suorituksen aikana.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Pysyvät viestit*

Tätä muistia käytetään keskusteluhistorian tallentamiseen eri istuntojen välillä. Se määritetään käyttämällä `chat_message_store_factory`:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Dynaaminen muisti*

Tämä muisti lisätään kontekstiin ennen agenttien suorittamista. Muistit voidaan tallentaa ulkoisiin palveluihin, kuten mem0:aan:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Agenttien havainnoitavuus**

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

MAF tarjoaa ennalta määritettyjä työvaiheita sisältäviä työnkulkuja tehtävien suorittamiseen. Näissä vaiheissa voidaan käyttää komponentteina tekoälyagentteja.

Työnkulut koostuvat erilaisista komponenteista, jotka mahdollistavat ohjausvirran paremman hallinnan. Työnkulut mahdollistavat myös **usean agentin orkestroinnin** ja **tarkistuspisteiden tallentamisen** työnkulun tilojen tallentamiseksi.

Työnkulun keskeiset komponentit ovat:

**Suorittajat**

Suorittajat vastaanottavat syöteviestejä, suorittavat niille määritetyt tehtävät ja tuottavat sitten tulosteviestin. Tämä vie työnkulkua eteenpäin kohti laajemman tehtävän suorittamista. Suorittajat voivat olla joko tekoälyagentteja tai mukautettua logiikkaa.

**Reunat**

Reunoilla määritetään viestien kulku työnkulussa. Ne voivat olla seuraavanlaisia:

*Suorat reunat* - Yksinkertaiset yksi yhteen -yhteydet suorittajien välillä:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Ehdolliset reunat* - Aktivoituvat, kun tietty ehto täyttyy. Jos esimerkiksi hotellihuoneita ei ole saatavilla, suorittaja voi ehdottaa muita vaihtoehtoja.

*Switch-case-reunat* - Ohjaavat viestit eri suorittajille määritettyjen ehtojen perusteella. Jos esimerkiksi matkustusasiakkaalla on etuoikeutettu pääsy, hänen tehtävänsä käsitellään toisessa työnkulussa.

*Haarautuvat reunat* - Lähettävät yhden viestin useisiin kohteisiin.

*Yhdistävät reunat* - Keräävät useita viestejä eri suorittajilta ja lähettävät ne yhteen kohteeseen.

**Tapahtumat**

Työnkulkujen havainnoitavuuden parantamiseksi MAF tarjoaa suorituksen seurantaan sisäänrakennettuja tapahtumia, kuten:

- `WorkflowStartedEvent`  - Työnkulun suoritus alkaa
- `WorkflowOutputEvent` - Työnkulku tuottaa tulosteen
- `WorkflowErrorEvent` - Työnkulussa tapahtuu virhe
- `ExecutorInvokeEvent`  - Suorittaja aloittaa käsittelyn
- `ExecutorCompleteEvent`  -  Suorittaja lopettaa käsittelyn
- `RequestInfoEvent` - Pyyntö lähetetään

## Edistyneet MAF-mallit

Yllä olevissa osioissa käsiteltiin Microsoft Agent Frameworkin keskeisiä käsitteitä. Kun rakennat monimutkaisempia agentteja, kannattaa harkita seuraavia edistyneitä malleja:

- **Väliohjelmistojen yhdistäminen**: Ketjuta useita väliohjelmistokäsittelijöitä (lokitus, todentaminen, nopeusrajoitukset) funktio- ja keskusteluväliohjelmistojen avulla, jotta voit hallita agentin toimintaa tarkasti.
- **Työnkulun tarkistuspisteiden tallentaminen**: Tallenna ja jatka pitkäkestoisia agenttiprosesseja työnkulun tapahtumien ja sarjoituksen avulla.
- **Dynaaminen työkalujen valinta**: Yhdistä työkalukuvausten RAG-haku MAF:n työkalujen rekisteröintiin, jotta kullakin kyselyllä näytetään vain oleelliset työkalut.
- **Usean agentin väliset tehtävänluovutukset**: Orkestroi erikoistuneiden agenttien välisiä tehtävänluovutuksia työnkulun reunojen ja ehdollisen reitityksen avulla.

## LangChain- ja LangGraph-agenttien isännöinti Microsoft Foundryssä

Microsoft Agent Framework on **kehysten välillä yhteentoimiva** — et ole rajoittunut MAF:lla kirjoitettuihin agentteihin. Jos sinulla on jo **LangChainilla** tai **LangGraphilla** rakennettu agentti, voit suorittaa sen **Microsoft Foundryn isännöitynä agenttina**. Tällöin Foundry hallitsee suoritusympäristöä, istuntoja, skaalausta, identiteettiä ja protokollien päätepisteitä, mutta agenttisi logiikka pysyy LangGraphissa.

Tämä tehdään `langchain_azure_ai.agents.hosting`-paketilla, joka tuo käännetyn LangGraph-kaavion käyttöön samoilla protokollilla, joita Foundryn isännöidyt agentit käyttävät.

**1. Asenna isännöintilisäosa:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting`-lisäosa asentaa Foundryn protokollakirjastot: `azure-ai-agentserver-responses` (OpenAI-yhteensopiva `/responses`-päätepiste) ja `azure-ai-agentserver-invocations` (yleiskäyttöinen `/invocations`-päätepiste).

**2. Valitse isännöintiprotokolla:**

| Protokolla | Isäntäluokka | Päätepiste | Käytä, kun |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Tarvitset OpenAI-yhteensopivaa keskustelua, suoratoistoa, vastaushistoriaa ja keskustelusäikeitä — suositeltu oletusvalinta keskusteluagenteille. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Tarvitset mukautetun JSON-rakenteen, webhook-tyyppisen päätepisteen tai muuta kuin keskustelupohjaista käsittelyä. |

Koska **Responses-rajapinta on Foundryn ensisijainen rajapinta agenttityyppiseen kehitykseen**, aloita useimpien agenttien kohdalla käyttämällä `ResponsesHostServer`.

**3. Määritä ympäristömuuttujat** (`az login` ensin, jotta `DefaultAzureCredential` voi todentaa):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kun agentti myöhemmin suoritetaan isännöitynä agenttina Foundryssä, alusta lisää `FOUNDRY_PROJECT_ENDPOINT`-muuttujan automaattisesti.

**4. Aseta LangGraph-agentti käytettäväksi Responses-protokollan kautta:**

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

Suorita agentti paikallisesti komennolla `python main.py` ja lähetä sitten Responses-pyyntö osoitteeseen `http://localhost:8088/responses`.

**Tärkeimmät toimintatavat:**

- **Keskustelut**: Asiakkaat jatkavat keskustelua välittämällä `previous_response_id`-tunnuksen tai `conversation`-tunnuksen. Jos kaaviosi on käännetty LangGraph-tarkistuspisteiden tallentajalla, Foundry liittää keskustelun tilan tarkistuspisteeseen (käytä tuotannossa pysyvää tarkistuspisteiden tallentajaa; `MemorySaver` sopii paikalliseen testaukseen).
- **Ihmisen osallistuminen**: Jos kaaviosi käyttää LangGraphin `interrupt()`-toimintoa, `ResponsesHostServer` tuo odottavan keskeytyksen näkyviin Responses-kohteena `function_call` / `mcp_approval_request`, ja asiakkaat jatkavat vastaavalla kohteella `function_call_output` / `mcp_approval_response`.
- **Käyttöönotto Foundryssä**: Tämä paikallinen `ResponsesHostServer`-esimerkki ei itsessään ole Foundryn käyttöönottomalli. Oikeaa käyttöönottoa varten noudata ajantasaista [isännöidyn agentin pika-aloitusopasta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), valitse sen LangChain/LangGraph-polku ja käytä ylläpidettyä [Foundryn isännöidyn agentin esimerkkiä](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Käyttöönotto edellyttää **Foundry Project Manager** -roolia sekä muita projektin ennakkovaatimuksia; tutustu malliin ennen resurssien käyttöönottoa.

Tästä esimerkistä on suoritettavissa oleva paikallinen versio tiedostossa [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Katso LangGraphin isännöinnin täydellinen opas, joka sisältää Invocations-protokollan, mukautetut pyyntökaaviot ja vianmäärityksen: [LangGraph-agenttien isännöinti Foundryn isännöityinä agentteina](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodiesimerkit 

Microsoft Agent Frameworkin koodiesimerkit löytyvät tästä repositoriosta `xx-python-agent-framework`- ja `xx-dotnet-agent-framework`-tiedostoista.

## Lisää kysymyksiä Microsoft Agent Frameworkista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoajoille ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.
## Edellinen oppitunti

[Tekoälyagenttien muisti](../13-agent-memory/README.md)

## Seuraava oppitunti

[Tietokoneen käyttöagenttien rakentaminen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->