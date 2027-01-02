[![Kako osmisliti dobre AI agente](../../../translated_images/hr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

# Obrazac dizajna za korištenje alata

Alati su zanimljivi jer AI agentima omogućuju širi raspon mogućnosti. Umjesto da agent ima ograničen skup radnji koje može izvršiti, dodavanjem alata može izvršavati širok raspon radnji. U ovom ćemo poglavlju razmotriti obrazac dizajna za korištenje alata, koji opisuje kako AI agenti mogu upotrebljavati određene alate za postizanje svojih ciljeva.

## Uvod

U ovoj lekciji nastojimo odgovoriti na sljedeća pitanja:

- Što je obrazac dizajna za korištenje alata?
- Za koje se slučajeve upotrebe može primijeniti?
- Koji su elementi/sastavni blokovi potrebni za implementaciju obrasca dizajna?
- Koja su posebna razmatranja pri upotrebi obrasca dizajna za korištenje alata za izradu pouzdanih AI agenata?

## Ciljevi učenja

Po završetku ove lekcije moći ćete:

- Definirati obrazac dizajna za korištenje alata i njegovu svrhu.
- Prepoznati slučajeve upotrebe na koje se može primijeniti obrazac dizajna za korištenje alata.
- Razumjeti ključne elemente potrebne za implementaciju obrasca dizajna.
- Prepoznati što je potrebno za osiguravanje pouzdanosti AI agenata koji koriste ovaj obrazac dizajna.

## Što je obrazac dizajna za korištenje alata?

Obrazac **korištenja alata** usredotočen je na omogućavanje LLM-ovima interakcije s vanjskim alatima radi postizanja određenih ciljeva. Alati su kod koji agent može izvršiti kako bi obavio radnje. Alat može biti jednostavna funkcija, primjerice kalkulator, ili poziv API-ja usluge treće strane, kao što je dohvaćanje cijene dionice ili vremenske prognoze. U kontekstu AI agenata, alati su osmišljeni tako da ih agenti izvršavaju kao odgovor na **pozive funkcija koje generira model**.

## Za koje se slučajeve upotrebe može primijeniti?

AI agenti mogu iskoristiti alate za obavljanje složenih zadataka, dohvaćanje informacija ili donošenje odluka. Obrazac dizajna za korištenje alata često se upotrebljava u situacijama koje zahtijevaju dinamičnu interakciju s vanjskim sustavima, kao što su baze podataka, web-usluge ili interpreteri koda. Ta je mogućnost korisna za niz različitih slučajeva upotrebe, uključujući:

- **Dinamičko dohvaćanje informacija:** Agenti mogu slati upite vanjskim API-jima ili bazama podataka kako bi dohvatili ažurne podatke (npr. slanje upita bazi podataka SQLite radi analize podataka, dohvaćanje cijena dionica ili vremenskih informacija).
- **Izvršavanje i tumačenje koda:** Agenti mogu izvršavati kod ili skripte radi rješavanja matematičkih problema, izrade izvješća ili izvođenja simulacija.
- **Automatizacija tijeka rada:** Automatizacija ponavljajućih tijekova rada ili tijekova rada s više koraka integracijom alata kao što su planeri zadataka, usluge e-pošte ili podatkovni kanali.
- **Korisnička podrška:** Agenti mogu komunicirati sa sustavima CRM, platformama za upravljanje zahtjevima ili bazama znanja kako bi riješili korisničke upite.
- **Generiranje i uređivanje sadržaja:** Agenti mogu koristiti alate kao što su provjera gramatike, sažimanje teksta ili procjena sigurnosti sadržaja za pomoć pri izradi sadržaja.

## Koji su elementi/odnosno sastavni blokovi potrebni za implementaciju obrasca dizajna za korištenje alata?

Ti sastavni blokovi omogućuju AI agentu obavljanje širokog raspona zadataka. Pogledajmo ključne elemente potrebne za implementaciju obrasca dizajna za korištenje alata:

- **Sheme/funkcija/alata**: Detaljne definicije dostupnih alata, uključujući naziv funkcije, svrhu, obavezne parametre i očekivane rezultate. Te sheme omogućuju LLM-u da razumije koji su alati dostupni i kako oblikovati valjane zahtjeve.

- **Logika izvršavanja funkcija**: Upravlja načinom i vremenom pozivanja alata na temelju korisnikove namjere i konteksta razgovora. To može uključivati module za planiranje, mehanizme usmjeravanja ili uvjetne tijekove koji dinamički određuju upotrebu alata.

- **Sustav za rukovanje porukama**: Komponente koje upravljaju tijekom razgovora između korisničkih unosa, odgovora LLM-a, poziva alata i izlaza alata.

- **Okvir za integraciju alata**: Infrastruktura koja povezuje agenta s različitim alatima, bilo da je riječ o jednostavnim funkcijama ili složenim vanjskim uslugama.

- **Rukovanje pogreškama i provjera valjanosti**: Mehanizmi za rješavanje pogrešaka pri izvršavanju alata, provjeru valjanosti parametara i upravljanje neočekivanim odgovorima.

- **Upravljanje stanjem**: Prati kontekst razgovora, prethodne interakcije s alatima i trajne podatke kako bi se osigurala dosljednost tijekom razgovora s više izmjena.

Zatim ćemo detaljnije razmotriti/pozivanje funkcija/alata.
 
### Pozivanje/funkcija/alata

Pozivanje funkcija glavni je način na koji omogućujemo velikim jezičnim modelima (LLM-ovima) interakciju s alatima. Pojmovi funkcija i alat često se upotrebljavaju kao sinonimi jer su funkcije (blokovi koda koji se mogu ponovno upotrebljavati) alati koje agenti koriste za izvršavanje zadataka. Da bi se pozvao kod funkcije, LLM mora usporediti korisnikov zahtjev s opisom funkcije. U tu se svrhu LLM-u šalje shema koja sadrži opise svih dostupnih funkcija. LLM zatim odabire funkciju koja najbolje odgovara zadatku i vraća njezin naziv i argumente. Odabrana se funkcija poziva, njezin se odgovor šalje natrag LLM-u, koji te informacije upotrebljava za odgovor na korisnikov zahtjev.

Da bi implementirali pozivanje funkcija za agente, razvojni inženjeri trebat će:

1. LLM model koji podržava pozivanje funkcija
2. Shemu koja sadrži opise funkcija
3. Kod za svaku opisanu funkciju

Za ilustraciju upotrijebimo primjer dohvaćanja trenutačnog vremena u nekom gradu:

1. **Inicijalizirajte LLM koji podržava pozivanje funkcija:**

    Ne podržavaju svi modeli pozivanje funkcija, stoga je važno provjeriti podržava li ga LLM koji upotrebljavate.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podržava pozivanje funkcija. Možemo započeti inicijalizacijom klijenta OpenAI za Azure OpenAI **API-ja Responses** (stabilnu `/openai/v1/` krajnju točku — nije potreban `api_version` endpoint). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Izradite shemu funkcije**:

    Zatim ćemo definirati JSON shemu koja sadrži naziv funkcije, opis njezina djelovanja te nazive i opise parametara funkcije.
    Zatim ćemo uzeti tu shemu i proslijediti je prethodno izrađenom klijentu, zajedno s korisnikovim zahtjevom za dohvaćanje vremena u San Franciscu. Važno je napomenuti da se vraća **poziv alata,** a ne **konačan** odgovor na pitanje. Kao što je ranije spomenuto, LLM vraća naziv funkcije koju je odabrao za zadatak i argumente koji će joj biti proslijeđeni.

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
  
1. **Kod funkcije potreban za izvršavanje zadatka:**

    Sada kada je LLM odabrao funkciju koju treba pokrenuti, potrebno je implementirati i izvršiti kod koji obavlja zadatak.
    Možemo implementirati kod za dohvaćanje trenutačnog vremena u Pythonu. Također ćemo morati napisati kod za izdvajanje naziva i argumenata iz response_message kako bismo dobili konačni rezultat.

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

Pozivanje funkcija ključno je za većinu, ako ne i sve, dizajne agenata koji koriste alate, no ponekad može biti izazovno implementirati ga od nule.
Kao što smo naučili u [2. lekciji](../../../02-explore-agentic-frameworks) okviri za izradu agenata nude nam unaprijed izrađene sastavne blokove za implementaciju korištenja alata.
 
## Primjeri korištenja alata uz okvire za izradu agenata

Evo nekoliko primjera implementacije obrasca dizajna za korištenje alata pomoću različitih okvira za izradu agenata:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> okvir je otvorenog koda za izradu AI agenata. Pojednostavnjuje pozivanje funkcija jer omogućuje definiranje alata kao Python funkcija s dekoratorom `@tool` . Okvir upravlja dvosmjernom komunikacijom između modela i vašeg koda. Omogućuje i pristup unaprijed izrađenim alatima kao što su File Search i Code Interpreter putem `FoundryChatClient`.

Sljedeći dijagram prikazuje postupak pozivanja funkcija pomoću Microsoft Agent Frameworka:

![pozivanje funkcija](../../../translated_images/hr/functioncalling-diagram.a84006fc287f6014.webp)

U Microsoft Agent Frameworku alati se definiraju kao funkcije s dekoratorom. Funkciju koju smo ranije vidjeli možemo pretvoriti u alat pomoću `get_current_time` funkcije koju smo vidjeli ranije pretvaramo u alat pomoću dekoratora `@tool` . Okvir će automatski serijalizirati funkciju i njezine parametre te izraditi shemu koju će poslati LLM-u.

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

#### Alati s MCP poslužitelja

Alati ne moraju biti funkcije u vašem kodu. Poslužitelj koji podržava Model Context Protocol (MCP, obrađen u [11. lekciji](../11-agentic-protocols/README.md)) , objavljuje svoje alate zajedno s njihovim shemama, a okvir ih može učitati na isti način na koji serijalizira funkciju s dekoratorom. `MCPStreamableHTTPTool` povezuje se s takvim poslužiteljem putem protokola HTTP, čita sheme alata i nudi ih modelu uz sve lokalne alate.

U donjem se primjeru koristi poslužitelj za pretraživanje weba koji hostira <a href="https://keenable.ai" target="_blank">Keenable</a>. Besplatan je za upotrebu i ne zahtijeva račun ni API ključ (zahtjevi se ograničavaju prema IP adresi), pa su vam potrebni samo vjerodajnici za vaš model. Kao i kod svakog udaljenog alata, upiti koje model sastavi šalju se tom poslužitelju.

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

Poslužitelj objavljuje dva alata, `search_web_pages` i `fetch_page_content`. Kada su za odgovor potrebne aktualne informacije, model poziva `search_web_pages`, prima naslove, URL-ove i tekstualne isječke te na temelju njih sastavlja odgovor; riječ je o istom postupku kao u `get_current_time` gornjem primjeru.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) upravljana je usluga, a ne drugi okvir za izradu agenata. Važno je gdje se alat izvršava: Foundry izvršava hostirane alate kao što je Code Interpreter, dok vaša aplikacija mora izvršiti poziv prilagođene funkcije i vratiti njezin rezultat. Razgovor može pohraniti povijest između izmjena; klasični API/run za niti nije potreban.

Zamislite prodajnog analitičara u tvrtki Contoso. Lokalna funkcija mogla bi dohvatiti odobrene podatke o prodaji. Zatim bi hostirani alat mogao analizirati te podatke bez izvršavanja koda koji je generirao model na radnoj stanici analitičara.

![Agentic Service na djelu](../../../translated_images/hr/agent-service-in-action.34fb465c9a84659e.webp)

Sljedeći primjer izdvaja korak analize pomoću sintetičkih podataka. Izravno poziva Responses API projekta, bez stvaranja trajnog agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) zahtijeva podržani model i regiju te može izazvati zasebnu naknadu za spremnik. Nije **obavezan** za bilježnicu ove lekcije.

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

## Koja su posebna razmatranja pri upotrebi obrasca dizajna za korištenje alata za izradu pouzdanih AI agenata?

Česta je zabrinutost u vezi sa SQL-om koji LLM-ovi dinamički generiraju sigurnost, osobito rizik od SQL injectiona ili zlonamjernih radnji, kao što su brisanje ili neovlaštena izmjena baze podataka. Iako su te zabrinutosti opravdane, mogu se učinkovito ublažiti pravilnim konfiguriranjem dozvola za pristup bazi podataka. Za većinu baza podataka to podrazumijeva konfiguriranje baze podataka samo za čitanje. Za usluge baza podataka kao što su PostgreSQL ili Azure SQL, aplikaciji treba dodijeliti ulogu (SELECT) samo za čitanje.

Pokretanje aplikacije u sigurnom okruženju dodatno povećava zaštitu. U poslovnim okruženjima podaci se obično izdvajaju iz operativnih sustava i pretvaraju u bazu podataka ili skladište podataka samo za čitanje sa shemom prilagođenom korisnicima. Time se osigurava sigurnost podataka, optimizacija za performanse i pristupačnost te ograničeni pristup aplikacije samo za čitanje.

## Ogledni kodovi

Dovršite [postavljanje bilježnice Foundry](../00-course-setup/README.md#verify-your-setup). Python bilježnica koristi lokalne funkcije alata; nije joj potreban udaljeni poslužitelj alata ni API ključ modela.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Imate li još pitanja o obrascima dizajna za korištenje alata?

Pridružite se poslužitelju [Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Radionica Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Radionica Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled Microsoft Agent Frameworka</a>

## Brzo testiranje ovog agenta (Neobavezno)

Nakon što naučite implementirati agente u produkciju u [16. lekciji](../16-deploying-scalable-agents/README.md), možete brzo testirati agente iz ove lekcije i provjeriti `TravelToolAgent` (pozivaju li i dalje svoje alate i odgovaraju li) pomoću [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Pogledajte [`tests/README.md`](../tests/README.md) kako ga pokrenuti.

## Prethodna lekcija

[Razumijevanje obrazaca agentičkog dizajna](../03-agentic-design-patterns/README.md)

## Sljedeća lekcija

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->