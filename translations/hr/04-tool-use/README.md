[![Kako osmisliti dobre AI agente](../../../translated_images/hr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknite gornju sliku za prikaz videozapisa ove lekcije)_

# Obrazac dizajna uporabe alata

Alati su zanimljivi jer AI agentima omogućuju širi raspon mogućnosti. Umjesto da agent ima ograničen skup radnji koje može izvršiti, dodavanjem alata agent sada može izvršavati širok raspon radnji. U ovom ćemo poglavlju razmotriti obrazac dizajna uporabe alata, koji opisuje kako AI agenti mogu upotrebljavati određene alate za postizanje svojih ciljeva.

## Uvod

U ovoj lekciji nastojimo odgovoriti na sljedeća pitanja:

- Što je obrazac dizajna uporabe alata?
- Za koje se slučajeve uporabe može primijeniti?
- Koji su elementi/gradivni blokovi potrebni za implementaciju obrasca dizajna?
- Koja posebna razmatranja treba uzeti u obzir pri uporabi obrasca dizajna uporabe alata za izradu pouzdanih AI agenata?

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Definirati obrazac dizajna uporabe alata i njegovu svrhu.
- Prepoznati slučajeve uporabe za koje je primjenjiv obrazac dizajna uporabe alata.
- Razumjeti ključne elemente potrebne za implementaciju obrasca dizajna.
- Prepoznati što treba uzeti u obzir kako bi se osigurala pouzdanost AI agenata koji upotrebljavaju ovaj obrazac dizajna.

## Što je obrazac dizajna uporabe alata?

Obrazac **dizajna uporabe alata** usredotočuje se na to da LLM-ovima omogući interakciju s vanjskim alatima radi postizanja određenih ciljeva. Alati su kod koji agent može izvršiti kako bi obavio radnje. Alat može biti jednostavna funkcija, primjerice kalkulator, ili poziv API-ja usluge treće strane, primjerice za dohvaćanje cijena dionica ili vremenske prognoze. U kontekstu AI agenata alati su osmišljeni tako da ih agenti izvršavaju kao odgovor na **pozive funkcija koje generira model**.

## Za koje se slučajeve uporabe može primijeniti?

AI agenti mogu se poslužiti alatima za izvršavanje složenih zadataka, dohvaćanje informacija ili donošenje odluka. Obrazac dizajna uporabe alata često se primjenjuje u scenarijima koji zahtijevaju dinamičku interakciju s vanjskim sustavima, primjerice bazama podataka, web-uslugama ili interpreterima koda. Ta je mogućnost korisna u nizu različitih slučajeva uporabe, uključujući:

- **Dinamičko dohvaćanje informacija:** Agenti mogu slati upite vanjskim API-jima ili bazama podataka kako bi dohvatili ažurne podatke (npr. slanje upita SQLite bazi podataka radi analize podataka, dohvaćanje cijena dionica ili vremenskih informacija).
- **Izvršavanje i tumačenje koda:** Agenti mogu izvršavati kod ili skripte radi rješavanja matematičkih problema, generiranja izvješća ili izvođenja simulacija.
- **Automatizacija tijekova rada:** Automatiziranje ponavljajućih tijekova rada ili tijekova rada s više koraka integracijom alata kao što su planeri zadataka, usluge e-pošte ili podatkovni cjevovodi.
- **Korisnička podrška:** Agenti mogu komunicirati sa sustavima CRM, platformama za obradu zahtjeva ili bazama znanja kako bi riješili upite korisnika.
- **Generiranje i uređivanje sadržaja:** Agenti se mogu poslužiti alatima kao što su provjera gramatike, sažimanje teksta ili procjena sigurnosti sadržaja kako bi pomogli u izradi sadržaja.

## Koji su elementi/gradivni blokovi potrebni za implementaciju obrasca dizajna uporabe alata?

Ti gradivni blokovi omogućuju AI agentu izvršavanje širokog raspona zadataka. Pogledajmo ključne elemente potrebne za implementaciju obrasca dizajna uporabe alata:

- **Sheme/funkcija**: Detaljne definicije dostupnih alata, uključujući naziv funkcije, njezinu svrhu, obavezne parametre i očekivane izlaze. Te sheme omogućuju LLM-u da razumije koji su alati dostupni i kako sastaviti valjane zahtjeve.

- **Logika izvršavanja funkcija**: Upravlja time kako i kada se alati pozivaju na temelju korisnikove namjere i konteksta razgovora. To može uključivati module za planiranje, mehanizme usmjeravanja ili uvjetne tokove koji dinamički određuju uporabu alata.

- **Sustav za obradu poruka**: Komponente koje upravljaju tijekom razgovora između korisničkih unosa, odgovora LLM-a, poziva alata i izlaza alata.

- **Okvir za integraciju alata**: Infrastruktura koja povezuje agenta s raznim alatima, bilo da se radi o jednostavnim funkcijama ili složenim vanjskim uslugama.

- **Rukovanje pogreškama i provjera valjanosti**: Mehanizmi za obradu pogrešaka pri izvršavanju alata, provjeru valjanosti parametara i upravljanje neočekivanim odgovorima.

- **Upravljanje stanjem**: Prati kontekst razgovora, prethodne interakcije s alatima i trajne podatke kako bi se osigurala dosljednost tijekom interakcija s više izmjena.

Zatim ćemo podrobnije razmotriti/pozivanje funkcija/alata.
 
### Pozivanje/funkcija/alata

Pozivanje funkcija glavni je način na koji modelima velikog jezika ((LLM-ovima)) omogućujemo interakciju s alatima. Često ćete vidjeti da se izrazi „funkcija” i „alat” upotrebljavaju kao istoznačnice jer su „funkcije” (blokovi koda za višekratnu uporabu) „alati” kojima se agenti služe za izvršavanje zadataka. Da bi se izvršio kod neke funkcije, LLM mora usporediti korisnikov zahtjev s opisom funkcije. U tu se svrhu LLM-u šalje shema koja sadrži opise svih dostupnih funkcija. LLM zatim odabire funkciju koja najviše odgovara zadatku i vraća njezin naziv i argumente. Odabrana funkcija se poziva, a njezin se odgovor šalje natrag LLM-u, koji te informacije upotrebljava za odgovor na korisnikov zahtjev.

Da bi razvojni inženjeri implementirali pozivanje funkcija za agente, potrebno je sljedeće:

1. Model LLM-a koji podržava pozivanje funkcija
2. Shema s opisima funkcija
3. Kod za svaku opisanu funkciju

Za ilustraciju upotrijebimo primjer dohvaćanja trenutačnog vremena u nekom gradu:

1. **Inicijalizirajte LLM koji podržava pozivanje funkcija:**

    Ne podržavaju svi modeli pozivanje funkcija, stoga je važno provjeriti podržava li ga LLM koji upotrebljavate.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podržava pozivanje funkcija. Za početak možemo inicijalizirati klijent OpenAI za Azure OpenAI **Responses API** (stabilnu `/openai/v1/` krajnju točku — nije potreban `api_version` dodatak). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Stvorite shemu funkcije**:

    Zatim ćemo definirati JSON shemu koja sadrži naziv funkcije, opis njezina rada te nazive i opise parametara funkcije.
    Potom ćemo tu shemu proslijediti prethodno stvorenom klijentu, zajedno s korisnikovim zahtjevom za dohvaćanje vremena u San Franciscu. Važno je napomenuti da se vraća **poziv alata** , a **ne** konačan odgovor na pitanje. Kao što je ranije spomenuto, LLM vraća naziv funkcije koju je odabrao za zadatak i argumente koji će joj se proslijediti.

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
    Možemo implementirati kod za dohvaćanje trenutačnog vremena u Pythonu. Trebat ćemo napisati i kod za izdvajanje naziva i argumenata iz response_message kako bismo dobili konačni rezultat.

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

Pozivanje funkcija temelj je većine, ako ne i svih dizajna uporabe alata agenata, no implementacija od početka ponekad može biti zahtjevna.
Kao što smo naučili u [2. lekciji](../../../02-explore-agentic-frameworks) okviri za izradu agenata pružaju nam unaprijed izrađene gradivne blokove za implementaciju uporabe alata.
 
## Primjeri uporabe alata u okvirima za izradu agenata

Evo nekoliko primjera implementacije obrasca dizajna uporabe alata s pomoću različitih okvira za izradu agenata:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> okvir je otvorenog koda za izradu AI agenata. Pojednostavljuje postupak uporabe pozivanja funkcija tako što vam omogućuje definiranje alata kao Python funkcija s `@tool` dekoratorom. Okvir upravlja povratnom komunikacijom između modela i vašeg koda. Omogućuje i pristup unaprijed izrađenim alatima kao što su File Search i Code Interpreter putem `FoundryChatClient`.

Sljedeći dijagram prikazuje postupak pozivanja funkcija u okviru Microsoft Agent Framework:

![pozivanje funkcija](../../../translated_images/hr/functioncalling-diagram.a84006fc287f6014.webp)

U okviru Microsoft Agent Framework alati se definiraju kao funkcije s dekoratorima. Funkciju koju smo ranije vidjeli možemo pretvoriti u alat tako da upotrijebimo `get_current_time` funkciju o kojoj smo ranije govorili s pomoću `@tool` dekoratora. Okvir će automatski serijalizirati funkciju i njezine parametre te stvoriti shemu za slanje LLM-u.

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

Alati ne moraju biti funkcije u vašem kodu. Poslužitelj koji podržava Model Context Protocol ((MCP, obrađen u [11. lekciji](../11-agentic-protocols/README.md)) ) objavljuje svoje alate zajedno s njihovim shemama, a okvir ih može učitati na isti način na koji serijalizira funkciju s dekoratorom. `MCPStreamableHTTPTool` povezuje se s takvim poslužiteljem putem HTTP-a, čita sheme alata i nudi ih modelu uz sve lokalne alate.

U primjeru u nastavku upotrebljava se poslužitelj za pretraživanje weba čiji je domaćin <a href="https://keenable.ai" target="_blank">Keenable</a>. Može se besplatno upotrebljavati bez računa ili API ključa (zahtjevi su ograničeni po IP adresi), pa su vam potrebne samo vjerodajnice za vaš model. Kao i kod svakog udaljenog alata, upiti koje model sastavlja šalju se tom poslužitelju.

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

Poslužitelj objavljuje dva alata, `search_web_pages` i `fetch_page_content`. Kad je za neko pitanje potrebno ažurno znanje, model poziva `search_web_pages`, prima naslove, URL-ove i tekstualne isječke te na temelju njih sastavlja odgovor, u istom ciklusu kao u `get_current_time` gornjem primjeru.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) upravljana je usluga, a ne drugi okvir za izradu agenata. Važno je gdje se alat izvršava: Foundry izvršava hostirane alate kao što je Code Interpreter, dok vaša aplikacija mora izvršiti poziv prilagođene funkcije i vratiti njezin rezultat. Razgovor može pohraniti povijest tijekom više izmjena; klasični API/za pokretanje niti nije potreban.

Zamislite analitičara prodaje u tvrtki Contoso. Lokalna funkcija mogla bi dohvatiti ovlaštene podatke o prodaji. Hostirani alat zatim bi mogao analizirati te podatke bez izvršavanja koda koji je generirao model na radnoj stanici analitičara.

![Agentic Service na djelu](../../../translated_images/hr/agent-service-in-action.34fb465c9a84659e.webp)

Sljedeći primjer izdvaja korak analize s pomoću sintetičkih podataka. Izravno poziva Responses API projekta, bez stvaranja trajnog agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) zahtijeva podržani model i regiju te može prouzročiti zaseban trošak za spremnik. Nije **obavezan** za bilježnicu ove lekcije.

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

## Koja posebna razmatranja treba uzeti u obzir pri uporabi obrasca dizajna uporabe alata za izradu pouzdanih AI agenata?

Česta je nedoumica u vezi sa SQL-om koji LLM-ovi dinamički generiraju sigurnost, osobito rizik od SQL injekcije ili zlonamjernih radnji, kao što su brisanje baze podataka ili neovlašteno mijenjanje njezina sadržaja. Iako su te nedoumice opravdane, mogu se učinkovito ublažiti pravilnim konfiguriranjem dozvola za pristup bazi podataka. Za većinu baza podataka to podrazumijeva postavljanje baze u način rada samo za čitanje. Za usluge baza podataka kao što su PostgreSQL ili Azure SQL aplikaciji treba dodijeliti ulogu (SELECT) samo za čitanje.

Pokretanje aplikacije u sigurnom okruženju dodatno povećava zaštitu. U poslovnim okruženjima podaci se obično izdvajaju iz operativnih sustava i transformiraju u bazu podataka ili skladište podataka samo za čitanje sa shemom prilagođenom korisnicima. Tim se pristupom osigurava da su podaci zaštićeni i optimizirani za performanse i pristupačnost te da aplikacija ima ograničen pristup samo za čitanje.

## Ogledni kodovi

Dovršite [postavljanje bilježnice u Foundryju](../00-course-setup/README.md#verify-your-setup). Pythonova bilježnica upotrebljava lokalne funkcije alata; nije joj potreban udaljeni poslužitelj alata ni API ključ modela.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Imate li još pitanja o obrascima dizajna uporabe alata?

Pridružite se poslužitelju [Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste se upoznali s drugim polaznicima, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Radionica Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Radionica Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled okvira Microsoft Agent Framework</a>

## Brzo testiranje ovog agenta (Neobavezno)

Nakon što naučite implementirati agente u [16. lekciji](../16-deploying-scalable-agents/README.md), možete brzo testirati agenta iz ove lekcije: `TravelToolAgent` (poziva li i dalje svoje alate i odgovara li?) pomoću [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Upute za pokretanje potražite u [`tests/README.md`](../tests/README.md) .

## Prethodna lekcija

[Razumijevanje obrazaca dizajna za agente](../03-agentic-design-patterns/README.md)

## Sljedeća lekcija

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->