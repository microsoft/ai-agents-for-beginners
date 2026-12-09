[![Hyvien tekoälyagenttien suunnittelu](../../../translated_images/fi/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Työkalujen käytön suunnittelumalli

Työkalut ovat kiinnostavia, koska niiden avulla tekoälyagentit voivat tehdä paljon monipuolisempia asioita. Ilman työkaluja agentin käytettävissä olisi vain rajallinen joukko toimintoja, mutta työkalun lisääminen antaa sille mahdollisuuden suorittaa monenlaisia toimintoja. Tässä luvussa tutustumme työkalujen käytön suunnittelumalliin, joka kuvaa, miten tekoälyagentit voivat käyttää tiettyjä työkaluja tavoitteidensa saavuttamiseen.

## Johdanto

Tässä oppitunnissa etsimme vastauksia seuraaviin kysymyksiin:

- Mikä on työkalujen käytön suunnittelumalli?
- Millaisiin käyttötapauksiin sitä voidaan soveltaa?
- Mitkä ovat/suunnittelumallin toteuttamiseen tarvittavat osat?
- Mitä erityisiä seikkoja on otettava huomioon, kun työkalujen käytön suunnittelumallilla rakennetaan luotettavia tekoälyagentteja?

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Määritellä työkalujen käytön suunnittelumallin ja sen tarkoituksen.
- Tunnistaa käyttötapaukset, joihin työkalujen käytön suunnittelumalli soveltuu.
- Ymmärtää suunnittelumallin toteuttamiseen tarvittavat keskeiset osat.
- Tunnistaa, mitä on otettava huomioon tämän suunnittelumallin avulla toteutettujen tekoälyagenttien luotettavuuden varmistamiseksi.

## Mikä on työkalujen käytön suunnittelumalli?

Työkalujen käytön **suunnittelumalli** keskittyy siihen, että LLM-mallit voivat käyttää ulkoisia työkaluja tiettyjen tavoitteiden saavuttamiseen. Työkalut ovat koodia, jonka agentti voi suorittaa toimintojen tekemiseksi. Työkalu voi olla yksinkertainen funktio, kuten laskin, tai kolmannen osapuolen palvelun API-kutsu, esimerkiksi osakekurssin hakeminen tai sääennusteen pyytäminen. Tekoälyagenttien yhteydessä työkalut on suunniteltu agenttien suoritettaviksi vastauksena **mallin luomiin funktiokutsuihin**.

## Millaisiin käyttötapauksiin sitä voidaan soveltaa?

Tekoälyagentit voivat hyödyntää työkaluja monimutkaisten tehtävien suorittamiseen, tiedon hakemiseen tai päätösten tekemiseen. Työkalujen käytön suunnittelumallia käytetään usein tilanteissa, joissa tarvitaan dynaamista vuorovaikutusta ulkoisten järjestelmien, kuten tietokantojen, verkkopalvelujen tai kooditulkkien, kanssa. Tästä on hyötyä monissa käyttötapauksissa, kuten seuraavissa:

- **Dynaaminen tiedonhaku:** Agentit voivat hakea ajantasaisia tietoja ulkoisista API-rajapinnoista tai tietokannoista (esim. tietojen hakeminen SQLite-tietokannasta analysointia varten sekä osakekurssien tai säätietojen noutaminen).
- **Koodin suoritus ja tulkinta:** Agentit voivat suorittaa koodia tai skriptejä matemaattisten ongelmien ratkaisemiseen, raporttien luomiseen tai simulaatioiden tekemiseen.
- **Työnkulkujen automatisointi:** Toistuvien tai monivaiheisten työnkulkujen automatisointi integroimalla työkaluja, kuten tehtävien ajoittimia, sähköpostipalveluja tai tietoputkia.
- **Asiakastuki:** Agentit voivat ratkaista käyttäjien kysymyksiä käyttämällä CRM-järjestelmiä, tukipyyntöalustoja tai tietämyskantoja.
- **Sisällön luominen ja muokkaaminen:** Agentit voivat hyödyntää kieliopin tarkistimia, tekstin tiivistäjiä tai sisällön turvallisuuden arviointityökaluja sisällön luomisen tukena.

## Mitkä ovat/työkalujen käytön suunnittelumallin toteuttamiseen tarvittavat osat?

Näiden osien avulla tekoälyagentti voi suorittaa monenlaisia tehtäviä. Tutustutaan työkalujen käytön suunnittelumallin toteuttamisen keskeisiin osiin:

- **Funktioiden/ja työkalujen skeemat**: Käytettävissä olevien työkalujen yksityiskohtaiset määritelmät, kuten funktion nimi, tarkoitus, vaaditut parametrit ja odotetut tulokset. Skeemojen avulla LLM ymmärtää, mitä työkaluja on käytettävissä ja miten kelvollisia pyyntöjä muodostetaan.

- **Funktioiden suorituslogiikka**: Määrittää, miten ja milloin työkaluja kutsutaan käyttäjän tarkoituksen ja keskustelun kontekstin perusteella. Tähän voi sisältyä suunnittelijamoduuleja, reititysmekanismeja tai ehdollisia työnkulkuja, joiden avulla työkalujen käyttö määräytyy dynaamisesti.

- **Viestien käsittelyjärjestelmä**: Komponentit, jotka hallitsevat keskustelun kulkua käyttäjän syötteiden, LLM-vastausten, työkalukutsujen ja työkalujen tulosteiden välillä.

- **Työkalujen integrointikehys**: Infrastruktuuri, joka yhdistää agentin erilaisiin työkaluihin, olivatpa ne yksinkertaisia funktioita tai monimutkaisia ulkoisia palveluja.

- **Virheiden käsittely ja validointi**: Mekanismit, joilla käsitellään työkalujen suoritusvirheitä, validoidaan parametreja ja hallitaan odottamattomia vastauksia.

- **Tilanhallinta**: Seuraa keskustelun kontekstia, aiempia työkalujen käyttökertoja ja pysyviä tietoja, jotta vuorovaikutus pysyy johdonmukaisena useiden keskusteluvuorojen aikana.

Seuraavaksi tarkastellaan funktioiden/ja työkalujen kutsumista tarkemmin.
 
### Funktioiden/ja työkalujen kutsuminen

Funktiokutsut ovat ensisijainen tapa antaa suurille kielimalleille (LLM-malleille) mahdollisuus käyttää työkaluja. Näet usein sanoja ”funktio” ja ”työkalu” käytettävän toistensa synonyymeina, koska ”funktiot” (uudelleenkäytettävän koodin lohkot) ovat työkaluja, joita agentit käyttävät tehtävien suorittamiseen. Jotta funktion koodi voidaan suorittaa, LLM:n on verrattava käyttäjän pyyntöä funktion kuvaukseen. Tätä varten LLM:lle lähetetään skeema, joka sisältää kaikkien käytettävissä olevien funktioiden kuvaukset. LLM valitsee sitten tehtävään sopivimman funktion ja palauttaa sen nimen ja argumentit. Valittu funktio suoritetaan, ja sen vastaus lähetetään takaisin LLM:lle, joka käyttää tietoja vastatakseen käyttäjän pyyntöön.

Kehittäjä tarvitsee agenttien funktiokutsujen toteuttamiseen seuraavat asiat:

1. funktiokutsuja tukevan LLM-mallin
2. skeeman, joka sisältää funktioiden kuvaukset
3. kunkin kuvatun funktion koodin

Havainnollistetaan tätä esimerkillä, jossa haetaan kaupungin tämänhetkinen aika:

1. **Alusta funktiokutsuja tukeva LLM:**

    Kaikki mallit eivät tue funktiokutsuja, joten on tärkeää varmistaa, että käyttämäsi LLM tukee niitä.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> tukee funktiokutsuja. Voimme aloittaa alustamalla OpenAI-asiakasohjelman Azure OpenAI -palvelua varten **Responses API** (vakaa `/openai/v1/` päätepiste — mitään `api_version` ei tarvita). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Luo funktion skeema**:

    Määritämme seuraavaksi JSON-skeeman, joka sisältää funktion nimen, kuvauksen funktion toiminnasta sekä funktion parametrien nimet ja kuvaukset.
    Välitämme tämän skeeman aiemmin luodulle asiakasohjelmalle yhdessä käyttäjän San Franciscon kellonaikaa koskevan pyynnön kanssa. On tärkeää huomata, että tuloksena palautuu **työkalukutsu** eikä **lopullinen** vastaus kysymykseen. Kuten aiemmin mainittiin, LLM palauttaa tehtävään valitsemansa funktion nimen ja sille välitettävät argumentit.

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

    Kun LLM on valinnut suoritettavan funktion, tehtävän suorittava koodi on toteutettava ja suoritettava.
    Voimme toteuttaa koodin tämänhetkisen kellonajan hakemiseen Pythonilla. Meidän on myös kirjoitettava koodi, jolla poimitaan nimi ja argumentit response_message lopullisen tuloksen saamiseksi.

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

Funktiokutsut ovat useimpien, elleivät kaikkien, agenttien työkalujen käyttöä koskevien suunnitteluratkaisujen ytimessä. Niiden toteuttaminen alusta alkaen voi kuitenkin joskus olla haastavaa.
Kuten opimme [oppitunnilla 2](../../../02-explore-agentic-frameworks) agenttikehykset tarjoavat valmiita osia työkalujen käytön toteuttamiseen.
 
## Esimerkkejä työkalujen käytöstä agenttikehyksissä

Seuraavassa on esimerkkejä siitä, miten työkalujen käytön suunnittelumalli voidaan toteuttaa eri agenttikehyksillä:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> on avoimen lähdekoodin tekoälykehys tekoälyagenttien rakentamiseen. Se yksinkertaistaa funktiokutsujen käyttöä antamalla sinun määritellä työkalut Python-funktioina, joissa käytetään `@tool` dekoraattoria. Kehys huolehtii mallin ja koodisi välisestä edestakaisesta viestinnästä. Se tarjoaa myös käyttöön valmiita työkaluja, kuten File Search ja Code Interpreter, seuraavien kautta: `FoundryChatClient`.

Seuraava kaavio havainnollistaa funktiokutsujen toimintaa Microsoft Agent Frameworkissa:

![funktiokutsut](../../../translated_images/fi/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkissa työkalut määritellään dekoraattorilla varustetuiksi funktioiksi. Voimme muuntaa aiemmin näkemämme `get_current_time` funktion työkaluksi käyttämällä `@tool` dekoraattoria. Kehys sarjallistaa funktion ja sen parametrit automaattisesti ja luo LLM:lle lähetettävän skeeman.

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

#### MCP-palvelimen työkalut

Työkalujen ei tarvitse olla omassa koodissasi määriteltyjä funktioita. Model Context Protocolia ((MCP), jota käsiteltiin [oppitunnilla 11](../11-agentic-protocols/README.md)) käyttävä palvelin julkaisee työkalunsa yhdessä skeemojensa kanssa, ja kehys voi ladata ne samalla tavalla kuin se sarjallistaa dekoraattorilla varustetun funktion. `MCPStreamableHTTPTool` muodostaa yhteyden tällaiseen palvelimeen HTTP:n kautta, lukee työkalujen skeemat ja tarjoaa ne mallille paikallisten työkalujen rinnalla.

Alla olevassa esimerkissä käytetään seuraavan ylläpitämää verkkohakupalvelinta: <a href="https://keenable.ai" target="_blank">Keenable</a>. Palvelun käyttö on maksutonta eikä siihen tarvita tiliä tai API-avainta (pyyntöjen määrää rajoitetaan IP-osoitteen mukaan), joten tarvitset tunnistetiedot vain malliasi varten. Kuten kaikkien etätyökalujen kohdalla, mallin muodostamat haut lähetetään kyseiselle palvelimelle.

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

Palvelin tarjoaa kaksi työkalua, `search_web_pages` ja `fetch_page_content`. Kun kysymys edellyttää ajantasaista tietoa, malli kutsuu `search_web_pages`, saa vastaukseksi otsikoita, URL-osoitteita ja tekstikatkelmia ja muodostaa niistä vastauksensa samalla tavalla kuin `get_current_time` yllä olevassa esimerkissä.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) on hallittu palvelu, ei toinen agenttikehys. Työkalun suorituspaikalla on merkitystä: Foundry suorittaa isännöityjä työkaluja, kuten Code Interpreteriä, kun taas sovelluksesi on suoritettava mukautettu funktiokutsu ja palautettava sen tulos. Keskustelun historia voidaan tallentaa useiden keskusteluvuorojen ajaksi; perinteistä thread/run-rajapintaa ei tarvita.

Kuvitellaan Contoson myyntianalyytikko. Paikallinen funktio voisi hakea valtuutetut myyntiluvut. Isännöity työkalu voisi sitten analysoida näitä lukuja suorittamatta mallin luomaa koodia analyytikon työasemalla.

![Agenttipalvelu käytännössä](../../../translated_images/fi/agent-service-in-action.34fb465c9a84659e.webp)

Seuraavassa esimerkissä analyysivaihe eristetään synteettisten lukujen avulla. Esimerkki kutsuu suoraan projektin Responses APIa luomatta pysyvää agenttia. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) edellyttää tuettua mallia ja aluetta, ja siitä voidaan periä erillinen konttimaksu. Se **ei ole** oppitunnin muistikirjan edellytys.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Mitä erityisiä seikkoja on otettava huomioon, kun työkalujen käytön suunnittelumallilla rakennetaan luotettavia tekoälyagentteja?

LLM-mallien dynaamisesti luoma SQL herättää usein tietoturvahuolia, erityisesti SQL-injektion tai haitallisten toimintojen, kuten tietokannan poistamisen tai tietojen peukaloinnin, riskin vuoksi. Nämä huolet ovat perusteltuja, mutta niitä voidaan tehokkaasti lieventää määrittämällä tietokannan käyttöoikeudet asianmukaisesti. Useimpien tietokantojen kohdalla tämä tarkoittaa tietokannan määrittämistä vain luku -tilaan. PostgreSQL:n tai Azure SQL:n kaltaisissa tietokantapalveluissa sovellukselle tulisi määrittää vain luku - (SELECT) rooli.

Sovelluksen suorittaminen suojatussa ympäristössä parantaa suojausta entisestään. Yritysympäristöissä tiedot yleensä poimitaan operatiivisista järjestelmistä ja muunnetaan vain luku -tietokantaan tai tietovarastoon, jonka skeema on käyttäjäystävällinen. Näin varmistetaan, että tiedot ovat suojattuja ja suorituskykyä sekä käytettävyyttä varten optimoituja ja että sovelluksella on niihin rajoitetut, vain luku -oikeudet.

## Esimerkkikoodit

Suorita ensin [Foundry-muistikirjan määritys](../00-course-setup/README.md#verify-your-setup). Python-muistikirja käyttää paikallisia työkalufunktioita; et tarvitse etätyökalupalvelinta tai mallin API-avainta.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Onko sinulla lisää kysymyksiä työkalujen käytön suunnittelumalleista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan neuvontatunteihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service -työpaja</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer -moniagenttityöpaja</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkin yleiskatsaus</a>

## Agentin savutestaus (Valinnainen)

Kun olet oppinut ottamaan agentteja käyttöön [oppitunnilla 16](../16-deploying-scalable-agents/README.md), voit savutestata tämän oppitunnin agentin ja tarkistaa, `TravelToolAgent` (kutsuuko se yhä työkalujaan ja vastaako se?) komennolla [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Katso [`tests/README.md`](../tests/README.md) ohjeet sen suorittamiseen.

## Edellinen oppitunti

[Tutustuminen agenttipohjaisiin suunnittelumalleihin](../03-agentic-design-patterns/README.md)

## Seuraava oppitunti

[Agenttipohjainen RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->