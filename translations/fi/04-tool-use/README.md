[![Kuinka suunnitella hyviä tekoälyagentteja](../../../translated_images/fi/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Napsauta yllä olevaa kuvaa katsellaksesi tämän oppitunnin videon)_

# Työkalun käyttö -suunnittelumalli

Työkalut ovat mielenkiintoisia, koska ne antavat tekoälyagenteille laajemman valikoiman kykyjä. Sen sijaan, että agentilla olisi rajallinen valikoima toimintoja, joita se voi suorittaa, työkalun lisäämällä agentti voi nyt suorittaa laajan valikoiman toimintoja. Tässä luvussa tarkastelemme Työkalun käyttö -suunnittelumallia, joka kuvaa, kuinka tekoälyagentit voivat käyttää tiettyjä työkaluja saavuttaakseen tavoitteensa.

## Johdanto

Tässä oppitunnissa pyrimme vastaamaan seuraaviin kysymyksiin:

- Mikä on työkalun käyttö -suunnittelumalli?
- Mihin käyttötapauksiin sitä voidaan soveltaa?
- Mitä elementtejä/rakennuspalikoita tarvitaan suunnittelumallin toteuttamiseen?
- Mitä erityisiä huomioita on tehtävä käyttäessä Työkalun käyttö -suunnittelumallia luotettavien tekoälyagenttien rakentamiseen?

## Oppimistavoitteet

Oppitunnin suorittamisen jälkeen osaat:

- Määritellä Työkalun käyttö -suunnittelumalli ja sen tarkoituksen.
- Tunnistaa käyttötapaukset, joissa Työkalun käyttö -suunnittelumalli soveltuu.
- Ymmärtää keskeiset elementit, jotka tarvitaan suunnittelumallin toteuttamiseen.
- Tunnistaa huomioitavat seikat luotettavuuden varmistamiseksi tekoälyagenteilla, jotka käyttävät tätä suunnittelumallia.

## Mikä on Työkalun käyttö -suunnittelumalli?

**Työkalun käyttö -suunnittelumalli** keskittyy antamaan suurikielimalleille (LLM) kyvyn olla vuorovaikutuksessa ulkoisten työkalujen kanssa tiettyjen tavoitteiden saavuttamiseksi. Työkalut ovat koodia, jota agentti voi suorittaa toimien toteuttamiseksi. Työkalu voi olla yksinkertainen funktio, kuten laskin, tai kolmannen osapuolen palvelun API-kutsu esimerkiksi osakekurssin tarkistamiseen tai sääennusteeseen. Tekoälyagenttien yhteydessä työkalut on suunniteltu suoritettaviksi agenteilta **mallin generoimien funktiokutsujen** vastauksena.

## Mihin käyttötapauksiin sitä voidaan soveltaa?

Tekoälyagentit voivat hyödyntää työkaluja monimutkaisten tehtävien suorittamiseen, tiedon hakemiseen tai päätösten tekemiseen. Työkalun käyttö -suunnittelumallia käytetään usein tilanteissa, joissa tarvitaan dynaamista vuorovaikutusta ulkoisten järjestelmien, kuten tietokantojen, verkkopalvelujen tai koodin tulkkien kanssa. Tämä kyky on hyödyllinen useissa käyttötapauksissa, mukaan lukien:

- **Dynaaminen tiedonhaku:** Agentit voivat hakea tietoja ulkoisista API-rajapinnoista tai tietokannoista saadakseen ajantasaisia tietoja (esim. SQLite-tietokannan kysely tietojen analysointia varten, osakekurssien tai säätilan hakeminen).
- **Koodin suoritus ja tulkinta:** Agentit voivat suorittaa koodia tai skriptejä ratkaistakseen matemaattisia ongelmia, laatia raportteja tai suorittaa simulaatioita.
- **Työnkulun automaatio:** Toistuvien tai monivaiheisten työnkulkujen automatisointi integroimalla työkaluja kuten tehtävien ajoittimia, sähköpostipalveluja tai dataputkia.
- **Asiakastuki:** Agentit voivat olla vuorovaikutuksessa CRM-järjestelmien, lipunmyyntialustojen tai tietopohjien kanssa ratkaistakseen käyttäjien kyselyt.
- **Sisällöntuotanto ja muokkaus:** Agentit voivat hyödyntää työkaluja kuten kielioppintarkistimia, tekstin tiivistäjiä tai sisällön turvallisuuden arvioijia avustaakseen sisällön luomisessa.

## Mitkä ovat elementit/rakennuspalikat, joita tarvitaan työkalun käyttö -suunnittelumallin toteuttamiseen?

Nämä rakennuspalikat mahdollistavat tekoälyagentille monenlaisten tehtävien suorittamisen. Katsotaanpa Työkalun käyttö -suunnittelumallin toteuttamiseen tarvittavia keskeisiä elementtejä:

- **Funktio-/työkalumallit:** Yksityiskohtaiset määritelmät käytettävissä olevista työkaluista, mukaan lukien funktion nimi, tarkoitus, vaaditut parametrit ja odotetut tulokset. Nämä mallit mahdollistavat LLM:n ymmärtää, mitä työkaluja on saatavilla ja kuinka rakentaa päteviä pyyntöjä.

- **Funktion suorituslogiikka:** Ohjaa, miten ja milloin työkaluja kutsutaan käyttäjän aikomuksen ja keskustelukontekstin perusteella. Tämä voi sisältää suunnittelumoduuleja, reititysmenetelmiä tai ehdollisia kulkuja, jotka määrittävät työkalujen käytön dynaamisesti.

- **Viestinkäsittelyjärjestelmä:** Komponentit, jotka hallitsevat keskustelun kulkua käyttäjän syötteiden, LLM-vastausten, työkalukutsujen ja työkalun vastausten välillä.

- **Työkalun integrointikehys:** Infrastruktuuri, joka yhdistää agentin erilaisiin työkaluihin, olivatpa ne yksinkertaisia funktioita tai monimutkaisia ulkoisia palveluita.

- **Virheenkäsittely ja validointi:** Mekanismit työkalun suorituksen virheiden käsittelyyn, parametrien validointiin ja odottamattomien vastausten hallintaan.

- **Tilanhallinta:** Seuraa keskustelukontekstia, aiempia työkalukäyttöjä ja periytyvää dataa varmistaakseen johdonmukaisuuden monikulkuisissa vuorovaikutuksissa.

Seuraavaksi tarkastellaan Funktio-/työkalukutsua tarkemmin.
 
### Funktio-/työkalukutsu

Funktiokutsu on ensisijainen tapa, jolla mahdollistamme suurikielimallien (LLM) vuorovaikutuksen työkalujen kanssa. Näet usein termit 'Funktio' ja 'Työkalu' käytettävän vaihdellen, koska 'funktiot' (uudelleenkäytettäviä koodilohkoja) ovat ne 'työkaluja', joita agentit käyttävät tehtävien suorittamiseen. Jotta funktion koodi voidaan kutsua, LLM:n on verrattava käyttäjän pyyntöä funktioiden kuvauksiin. Tätä varten LLM:lle lähetetään skeema, joka sisältää kaikkien käytettävissä olevien funktioiden kuvaukset. LLM valitsee sitten tehtävään sopivimman funktion ja palauttaa sen nimen ja argumentit. Valittu funktio suoritetaan, sen vastaus lähetetään takaisin LLM:lle, joka käyttää tietoa vastatakseen käyttäjän pyyntöön.

Kehittäjien käyttöön funktiokutsujen toteuttamiseksi agenteilla tarvitsette:

1. LLM-malli, joka tukee funktiokutsua
2. Skeema, joka sisältää funktioiden kuvaukset
3. Koodi kullekin kuvatulle funktiolle

Käytetään esimerkkinä ajankohdan hakua kaupungissa havainnollistamaan:

1. **Alusta LLM, joka tukee funktiokutsuja:**

    Kaikki mallit eivät tue funktiokutsuja, joten on tärkeää tarkistaa, että käyttämäsi LLM tukee sitä. <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> tukee funktiokutsuja. Voimme aloittaa käynnistämällä OpenAI-asiakkaan Azure OpenAI **Responses API:n** (vakaa `/openai/v1/` päätepiste — `api_version` ei tarvita). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Luo funktioskema**:

    Seuraavaksi määrittelemme JSON-skeman, joka sisältää funktion nimen, kuvauksen siitä mitä funktio tekee, sekä funktion parametrien nimet ja kuvaukset.
    Otamme tämän skeman ja annamme sen edellä luodulle asiakkaalle yhdessä käyttäjän pyynnön kanssa etsiä aika San Franciscossa. Tärkeää huomata on, että **työkalukutsu** on se, mitä palautetaan, **ei** kysymyksen lopullinen vastaus. Kuten aiemmin mainittiin, LLM palauttaa sen funktion nimen, jonka se valitsi tehtävään, ja sille välitettävät argumentit.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Tehtävän suorittamiseen tarvittava funktion koodi:**

    Nyt kun LLM on valinnut, mikä funktio pitää suorittaa, tehtävän suorittava koodi täytyy toteuttaa ja ajaa.
    Voimme toteuttaa koodin nykyisen ajan hakemiseksi Pythonilla. Meidän täytyy myös kirjoittaa koodi, joka purkaa nimen ja argumentit response_message-viestistä saadaksemme lopullisen tuloksen.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Funktion kutsuminen on useimpien, ellei kaikkien agenttityökalujen käytön suunnittelun ydin, mutta sen toteuttaminen alusta alkaen voi joskus olla haastavaa.
Kuten opimme [Oppitunnissa 2](../../../02-explore-agentic-frameworks), agenttipohjaiset kehykset tarjoavat meille valmiita rakennuspalikoita työkalujen käyttöönottoon.
 
## Työkalujen käyttöesimerkkejä agenttipohjaisilla kehyksillä

Tässä on joitain esimerkkejä siitä, miten voit toteuttaa työkalujen käyttöön liittyvän suunnittelumallin eri agenttipohjaisten kehysten avulla:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> on avoimen lähdekoodin tekoälykehys tekoälyagenttien rakentamiseen. Se yksinkertaistaa funktion kutsumisen prosessia sallimalla työkalujen määrittelyn Python-funktioina `@tool`-koristelijan avulla. Kehys hoitaa viestinnän mallin ja koodisi välillä. Se tarjoaa myös pääsyn valmiiksi rakennettuihin työkaluihin, kuten Tiedostohakuun ja Koodin tulkkiin `FoundryChatClient` kautta.

Seuraava kaavio havainnollistaa funktion kutsumisen prosessia Microsoft Agent Frameworkilla:

![funktion kutsuminen](../../../translated_images/fi/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkissa työkalut määritellään koristelluiksi funktioiksi. Voimme muuntaa aiemmin nähdyn `get_current_time`-funktion työkaluksi käyttämällä `@tool`-koristelijaa. Kehys sarjoittaa automaattisesti funktion ja sen parametrit, luoden skeeman, joka lähetetään LLM:lle.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Työkaluja MCP-palvelimelta

Työkalujen ei tarvitse olla omassa koodissasi funktioita. Palvelin, joka käyttää Model Context Protocolia (MCP, käsitelty luvussa [Lesson 11](../11-agentic-protocols/README.md)), julkaisee työkalunsa yhdessä niiden skeemojen kanssa, ja kehys voi ladata ne samalla tavalla kuin se sarjoittaa koristellun funktion. `MCPStreamableHTTPTool` yhdistää tällaiselle palvelimelle HTTP:n yli, lukee työkaluskeemat ja tarjoaa ne mallille yhdessä paikallisten työkalujen kanssa.

Alla oleva esimerkki käyttää <a href="https://keenable.ai" target="_blank">Keenable</a>-isännöimää verkkohakupalvelinta. Se on ilmainen käyttää ilman tiliä tai API-avainta (pyynnöt on ositettu IP-osoittain), joten ainoat tunnistetiedot, joita tarvitset, ovat mallisi tunnukset. Kuten minkä tahansa etätyökalun kanssa, mallin kirjoittamat kyselyt lähetetään tälle palvelimelle.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Palvelin julkaisee kaksi työkalua, `search_web_pages` ja `fetch_page_content`. Kun kysymys tarvitsee ajankohtaista tietoa, malli kutsuu `search_web_pages`, saa takaisin otsikoita, URL-osoitteita ja tekstikatkelmia, ja kirjoittaa vastauksensa niistä, sama silmukka kuin yllä olevassa `get_current_time`-esimerkissä.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> on uudempi agenttipohjainen kehys, jonka tarkoituksena on antaa kehittäjille mahdollisuus rakentaa, ottaa käyttöön ja skaalata turvallisesti korkealaatuisia ja laajennettavia tekoälyagentteja ilman, että heidän tarvitsee hallita taustalla olevia laskenta- ja tallennusresursseja. Se on erityisen hyödyllinen yrityssovelluksissa, koska se on täysin hallinnoitu palvelu yritystason tietoturvalla.

Verrattuna suoraan LLM-rajapinnan kehittämiseen Microsoft Foundry Agent Service tarjoaa joitakin etuja, mukaan lukien:

- Automaattinen työkalujen kutsuminen – ei tarvitse jäsentää työkalukutsua, käynnistää työkalua ja käsitellä vastausta; kaikki tämä tehdään nyt palvelinpuolella
- Turvallisesti hallinnoidut tiedot – sen sijaan, että hallitsisit omaa keskustelutilaa, voit tukeutua ketjuihin tallentaaksesi kaiken tarvitsemasi tiedon
- Valmiit työkalut – työkaluja, joilla voit olla vuorovaikutuksessa tietolähteidesi kanssa, kuten Bing, Azure AI Search ja Azure Functions.

Microsoft Foundry Agent Servicen työkalut voidaan jakaa kahteen kategoriaan:

1. Tietotyökalut:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Grounding with Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">Tiedostohaku</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Toimintatyökalut:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Funktiokutsu</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Koodin tulkki</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">OpenAPI-määrätyt työkalut</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

Agenttipalvelu mahdollistaa näiden työkalujen käytön yhdessä `toolset`-muodostelmana. Se hyödyntää myös `threads`, jotka seuraavat tietyn keskustelun viestihistoriaa.

Kuvittele, että olet myyntiedustaja yrityksessä nimeltä Contoso. Haluat kehittää keskustelurobotin, joka voi vastata myyntitietoihisi liittyviin kysymyksiin.

Seuraava kuva havainnollistaa, miten voisit käyttää Microsoft Foundry Agent Serviceä analysoidaksesi myyntitietojasi:

![Agentic Service In Action](../../../translated_images/fi/agent-service-in-action.34fb465c9a84659e.webp)

Käyttääksesi jotakin näistä työkaluista palvelun kanssa, voimme luoda clientin ja määrittää työkalun tai työkalusarjan. Käytännössä tämän toteuttamiseen voimme käyttää seuraavaa Python-koodia. LLM pystyy tarkastamaan työkalusarjan ja päättämään, käyttääkö se käyttäjän luomaa funktiota, `fetch_sales_data_using_sqlite_query`, vai valmista Code Interpreteria käyttäjän pyynnöstä riippuen.

```python 
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from fetch_sales_data_functions import fetch_sales_data_using_sqlite_query # fetch_sales_data_using_sqlite_query function which can be found in a fetch_sales_data_functions.py file.
from azure.ai.projects.models import ToolSet, FunctionTool, CodeInterpreterTool

project_client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str=os.environ["PROJECT_CONNECTION_STRING"],
)

# Initialize toolset
toolset = ToolSet()

# Initialize function calling agent with the fetch_sales_data_using_sqlite_query function and adding it to the toolset
fetch_data_function = FunctionTool(fetch_sales_data_using_sqlite_query)
toolset.add(fetch_data_function)

# Initialize Code Interpreter tool and adding it to the toolset. 
code_interpreter = CodeInterpreterTool()
toolset.add(code_interpreter)

agent = project_client.agents.create_agent(
    model="gpt-5-mini", name="my-agent", instructions="You are helpful agent", 
    toolset=toolset
)
```

## Mitkä ovat erityiset huomioitavat seikat Tool Use Design Patternin käytössä luotettavien tekoälyagenttien rakentamiseksi?

Yleinen huolenaihe LLM:ien dynaamisesti generoiman SQL:n yhteydessä on turvallisuus, erityisesti SQL-injektio tai haitalliset toimet kuten tietokannan poistaminen tai manipulointi. Vaikka nämä huolenaiheet ovat perusteltuja, ne voidaan tehokkaasti ehkäistä konfiguroimalla tietokantaan pääsyn oikeudet asianmukaisesti. Useimmissa tietokannoissa tämä tarkoittaa tietokannan määrittämistä vain luku -tilaan. Tietokantapalveluissa kuten PostgreSQL tai Azure SQL sovellukselle tulisi myöntää vain lukuoikeudet (SELECT-rooli).

Sovelluksen ajaminen turvallisessa ympäristössä lisää suojaa entisestään. Yritysympäristöissä data yleensä haetaan ja muutetaan operatiivisista järjestelmistä vain luku -tietokantaan tai tietovarastoon käyttäjäystävällisellä skeemalla. Tämä lähestymistapa varmistaa, että data on turvallista, optimoitua suorituskyvyn ja saatavuuden kannalta, ja että sovelluksella on rajoitettu vain luku -käyttöoikeus.

## Esimerkkikoodeja

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Lisäkysymyksiä Tool Use Design Patternista?

Liity [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) -yhteisöön tavata muita oppijoita, osallistua toimistoaikoihin ja saada vastauksia tekoälyagenteistasi kysymyksiin.

## Lisäresursseja

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer -moniagenttityöpaja</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework -yleiskatsaus</a>

## Tämän agentin savu-testaus (valinnainen)

Kun opit ottamaan agentit käyttöön [Oppitunti 16:ssa](../16-deploying-scalable-agents/README.md), voit savu-testata tämän oppitunnin `TravelToolAgent` (kutsutaanko se edelleen työkalujaan ja vastataanko?) käyttäen [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Katso [`tests/README.md`](../tests/README.md) kuinka suorittaa se.

## Edellinen oppitunti

[Agenttisen suunnittelumallin ymmärtäminen](../03-agentic-design-patterns/README.md)

## Seuraava oppitunti

[Agenttinen RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->