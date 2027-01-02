[![Ako navrhovať dobrých agentov umelej inteligencie](../../../translated_images/sk/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

# Návrhový vzor používania nástrojov

Nástroje sú zaujímavé, pretože agentom umelej inteligencie umožňujú širší rozsah možností. Namiesto obmedzenej množiny činností, ktoré môže agent vykonávať, mu pridanie nástroja umožní vykonávať širokú škálu činností. V tejto kapitole sa pozrieme na návrhový vzor používania nástrojov, ktorý opisuje, ako môžu agenti umelej inteligencie používať konkrétne nástroje na dosiahnutie svojich cieľov.

## Úvod

V tejto lekcii sa pokúsime odpovedať na tieto otázky:

- Čo je návrhový vzor používania nástrojov?
- V akých prípadoch použitia ho možno uplatniť?
- Aké prvky/stavebné bloky sú potrebné na implementáciu návrhového vzoru?
- Aké osobitné aspekty treba zohľadniť pri používaní návrhového vzoru používania nástrojov na tvorbu dôveryhodných agentov umelej inteligencie?

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Definovať návrhový vzor používania nástrojov a jeho účel.
- Určiť prípady použitia, v ktorých možno uplatniť návrhový vzor používania nástrojov.
- Porozumieť kľúčovým prvkom potrebným na implementáciu návrhového vzoru.
- Rozpoznať aspekty dôležité na zaistenie dôveryhodnosti agentov umelej inteligencie využívajúcich tento návrhový vzor.

## Čo je návrhový vzor používania nástrojov?

Návrhový vzor **používania nástrojov** sa zameriava na to, aby LLM mohli pracovať s externými nástrojmi a dosahovať konkrétne ciele. Nástroje sú kód, ktorý môže agent spustiť na vykonanie určitých činností. Nástrojom môže byť jednoduchá funkcia, napríklad kalkulačka, alebo volanie rozhrania API služby tretej strany, napríklad na zistenie ceny akcií či predpovede počasia. V kontexte agentov umelej inteligencie sú nástroje navrhnuté tak, aby ich agenti spúšťali v reakcii na **volania funkcií generované modelom**.

## V akých prípadoch použitia ho možno uplatniť?

Agenti umelej inteligencie môžu využívať nástroje na vykonávanie zložitých úloh, získavanie informácií alebo rozhodovanie. Návrhový vzor používania nástrojov sa často používa v situáciách, ktoré vyžadujú dynamickú interakciu s externými systémami, ako sú databázy, webové služby alebo interpretery kódu. Táto schopnosť sa hodí na rôzne prípady použitia vrátane:

- **Dynamické získavanie informácií:** Agenti môžu vyhľadávať aktuálne údaje v externých rozhraniach API alebo databázach (napríklad dopytovanie databázy SQLite na účely analýzy údajov či získavanie cien akcií alebo informácií o počasí).
- **Spúšťanie a interpretácia kódu:** Agenti môžu spúšťať kód alebo skripty na riešenie matematických problémov, tvorbu zostáv alebo vykonávanie simulácií.
- **Automatizácia pracovných postupov:** Automatizácia opakujúcich sa alebo viacstupňových pracovných postupov pomocou integrácie nástrojov, ako sú plánovače úloh, e-mailové služby alebo dátové kanály.
- **Zákaznícka podpora:** Agenti môžu pracovať so systémami CRM, platformami na správu požiadaviek alebo vedomostnými databázami a riešiť otázky používateľov.
- **Tvorba a úprava obsahu:** Agenti môžu pri tvorbe obsahu využívať nástroje, ako sú kontrola gramatiky, sumarizácia textu alebo hodnotenie bezpečnosti obsahu.

## Aké prvky/stavebné bloky sú potrebné na implementáciu návrhového vzoru používania nástrojov?

Tieto stavebné bloky umožňujú agentovi umelej inteligencie vykonávať širokú škálu úloh. Pozrime sa na kľúčové prvky potrebné na implementáciu návrhového vzoru používania nástrojov:

- **Schémy/funkcií a nástrojov**: Podrobné definície dostupných nástrojov vrátane názvu funkcie, účelu, požadovaných parametrov a očakávaných výstupov. Tieto schémy umožňujú LLM zistiť, ktoré nástroje sú k dispozícii a ako zostaviť platné požiadavky.

- **Logika spúšťania funkcií**: Určuje, ako a kedy sa nástroje vyvolávajú na základe zámeru používateľa a kontextu konverzácie. Môže zahŕňať plánovacie moduly, mechanizmy smerovania alebo podmienené postupy, ktoré dynamicky určujú použitie nástrojov.

- **Systém spracovania správ**: Komponenty, ktoré riadia priebeh konverzácie medzi vstupmi používateľa, odpoveďami LLM, volaniami nástrojov a výstupmi nástrojov.

- **Rámec integrácie nástrojov**: Infraštruktúra, ktorá pripája agenta k rôznym nástrojom, či už ide o jednoduché funkcie alebo zložité externé služby.

- **Spracovanie chýb a overovanie**: Mechanizmy na riešenie zlyhaní pri spúšťaní nástrojov, overovanie parametrov a spracovanie neočakávaných odpovedí.

- **Správa stavu**: Sleduje kontext konverzácie, predchádzajúce interakcie s nástrojmi a trvalé údaje, aby sa zabezpečila konzistentnosť počas viackolových interakcií.

Ďalej sa podrobnejšie pozrime na/volanie funkcií a nástrojov.
 
### Volanie/funkcií a nástrojov

Volanie funkcií je hlavným spôsobom, ktorým umožňujeme veľkým jazykovým modelom (LLM) pracovať s nástrojmi. Pojmy „funkcia“ a „nástroj“ sa často používajú zameniteľne, pretože „funkcie“ (bloky opakovane použiteľného kódu) sú „nástroje“, ktoré agenti používajú na vykonávanie úloh. Aby bolo možné spustiť kód funkcie, LLM musí porovnať požiadavku používateľa s opisom funkcie. Na tento účel sa LLM odošle schéma obsahujúca opisy všetkých dostupných funkcií. LLM potom vyberie najvhodnejšiu funkciu pre danú úlohu a vráti jej názov a argumenty. Vybraná funkcia sa spustí a jej odpoveď sa odošle späť LLM, ktoré tieto informácie použije na odpoveď na požiadavku používateľa.

Ak chcú vývojári implementovať volanie funkcií pre agentov, potrebujú:

1. Model LLM podporujúci volanie funkcií
2. Schému obsahujúcu opisy funkcií
3. Kód každej opísanej funkcie

Ukážme si to na príklade zistenia aktuálneho času v meste:

1. **Inicializujte LLM podporujúce volanie funkcií:**

    Nie všetky modely podporujú volanie funkcií, preto je dôležité overiť si, či ho podporuje LLM, ktoré používate.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podporuje volanie funkcií. Začať môžeme inicializáciou klienta OpenAI pre Azure OpenAI **Responses API** (stabilný `/openai/v1/` koncový bod — bez `api_version` potrebného). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Vytvorte schému funkcie**:

    Ďalej definujeme schému JSON, ktorá obsahuje názov funkcie, opis jej činnosti a názvy a opisy jej parametrov.
    Potom túto schému spolu s požiadavkou používateľa na zistenie času v San Franciscu odovzdáme predtým vytvorenému klientovi. Dôležité je uvedomiť si, že sa vráti **volanie nástroja** , a nie **konečná** odpoveď na otázku. Ako už bolo uvedené, LLM vráti názov funkcie, ktorú vybralo pre danú úlohu, a argumenty, ktoré sa jej odovzdajú.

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
  
1. **Kód funkcie potrebný na vykonanie úlohy:**

    Teraz, keď LLM vybralo funkciu, ktorú treba spustiť, je potrebné implementovať a vykonať kód na splnenie úlohy.
    Kód na zistenie aktuálneho času môžeme implementovať v jazyku Python. Budeme tiež musieť napísať kód na extrahovanie názvu a argumentov z response_message na získanie konečného výsledku.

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

Volanie funkcií je základom väčšiny, ak nie všetkých návrhových vzorov používania nástrojov agentmi, jeho implementácia od začiatku však môže byť niekedy náročná.
Ako sme sa dozvedeli v [lekcii 2](../../../02-explore-agentic-frameworks) agentové rámce poskytujú vopred pripravené stavebné bloky na implementáciu používania nástrojov.
 
## Príklady používania nástrojov s agentovými rámcami

Tu je niekoľko príkladov implementácie návrhového vzoru používania nástrojov pomocou rôznych agentových rámcov:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> je otvorený rámec umelej inteligencie na tvorbu agentov. Zjednodušuje používanie volania funkcií tým, že umožňuje definovať nástroje ako funkcie Pythonu s dekorátorom `@tool` . Rámec zabezpečuje obojsmernú komunikáciu medzi modelom a vaším kódom. Prostredníctvom `FoundryChatClient`.

poskytuje aj prístup k vopred pripraveným nástrojom, ako sú File Search a Code Interpreter. Nasledujúci diagram znázorňuje proces volania funkcií v Microsoft Agent Framework:

![volanie funkcií](../../../translated_images/sk/functioncalling-diagram.a84006fc287f6014.webp)

V Microsoft Agent Framework sa nástroje definujú ako funkcie s dekorátormi. Funkciu, ktorú sme videli predtým, môžeme zmeniť na nástroj pomocou `get_current_time` funkciu, ktorú sme videli predtým, môžeme zmeniť na nástroj pomocou dekorátora `@tool` . Rámec automaticky serializuje funkciu a jej parametre a vytvorí schému, ktorá sa odošle LLM.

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

#### Nástroje zo servera MCP

Nástroje nemusia byť funkciami vo vašom vlastnom kóde. Server, ktorý podporuje Model Context Protocol (MCP, ktorému sa venuje [lekcia 11](../11-agentic-protocols/README.md)) , zverejňuje svoje nástroje spolu s ich schémami a rámec ich môže načítať rovnako, ako serializuje funkciu s dekorátorom. `MCPStreamableHTTPTool` sa pripája k takémuto serveru cez HTTP, načíta schémy nástrojov a sprístupní ich modelu spolu s prípadnými lokálnymi nástrojmi.

Nasledujúci príklad používa server webového vyhľadávania, ktorý prevádzkuje <a href="https://keenable.ai" target="_blank">Keenable</a>. Je bezplatný a možno ho používať bez účtu či kľúča API (počet požiadaviek je obmedzený podľa adresy IP), takže jediné prihlasovacie údaje, ktoré potrebujete, sú údaje pre váš model. Tak ako pri každom vzdialenom nástroji sa dopyty vytvorené modelom odosielajú na tento server.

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

Server zverejňuje dva nástroje, `search_web_pages` a `fetch_page_content`. Keď otázka vyžaduje aktuálne informácie, model zavolá `search_web_pages`, získa názvy, adresy URL a úryvky textu a na ich základe vytvorí odpoveď. Ide o rovnaký postup ako v `get_current_time` príklade vyššie.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) je spravovaná služba, nie druhý agentový rámec. Záleží na tom, kde sa nástroj spúšťa: Foundry spúšťa hosťované nástroje, ako je Code Interpreter, zatiaľ čo vlastné volanie funkcie musí spustiť vaša aplikácia a vrátiť jeho výsledok. Konverzácia môže uchovávať históriu medzi jednotlivými ťahmi; klasické rozhranie API/run pre vlákna nie je potrebné.

Predstavte si obchodného analytika v spoločnosti Contoso. Lokálna funkcia by mohla načítať oprávnene prístupné údaje o predaji. Hosťovaný nástroj by potom mohol tieto údaje analyzovať bez spúšťania kódu vytvoreného modelom na pracovnej stanici analytika.

![Agentová služba v praxi](../../../translated_images/sk/agent-service-in-action.34fb465c9a84659e.webp)

Nasledujúci príklad samostatne ukazuje krok analýzy pomocou syntetických údajov. Volá priamo rozhranie Responses API projektu bez vytvorenia trvalého agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vyžaduje podporovaný model a oblasť a môže byť spoplatnený samostatne za používanie kontajnera. Na tento **kurz** nie je potrebný.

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

## Aké osobitné aspekty treba zohľadniť pri používaní návrhového vzoru používania nástrojov na tvorbu dôveryhodných agentov umelej inteligencie?

Častou obavou pri SQL dotazoch generovaných dynamicky pomocou LLM je bezpečnosť, najmä riziko injekcie SQL alebo škodlivých činností, ako je odstránenie či pozmenenie databázy. Tieto obavy sú oprávnené, možno ich však účinne zmierniť správnym nastavením prístupových oprávnení k databáze. Pri väčšine databáz to znamená nastaviť databázu na režim iba na čítanie. V prípade databázových služieb, ako sú PostgreSQL alebo Azure SQL, by sa aplikácii mala priradiť rola iba na čítanie (SELECT) .

Ochranu ďalej zvyšuje spúšťanie aplikácie v zabezpečenom prostredí. V podnikových scenároch sa údaje zvyčajne extrahujú a transformujú z prevádzkových systémov do databázy alebo dátového skladu s prístupom iba na čítanie a so zrozumiteľnou schémou. Tento prístup zabezpečuje ochranu údajov, optimalizuje ich výkon a dostupnosť a obmedzuje prístup aplikácie na čítanie.

## Ukážkové kódy

Dokončite nastavenie [notebooku Foundry](../00-course-setup/README.md#verify-your-setup). Notebook v jazyku Python používa lokálne funkcie nástrojov; nepotrebuje vzdialený server nástrojov ani kľúč API modelu.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Máte ďalšie otázky o návrhových vzoroch používania nástrojov?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch umelej inteligencie.

## Ďalšie zdroje

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop služby Azure AI Agents</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop Contoso Creative Writer s viacerými agentmi</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prehľad Microsoft Agent Framework</a>

## Testovanie tohto agenta (Nepovinné)

Po tom, čo sa naučíte nasadzovať agentov v [lekcii 16](../16-deploying-scalable-agents/README.md), môžete otestovať, či tento agent z lekcie `TravelToolAgent` (stále volá svoje nástroje a odpovedá,) pomocou [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Postup spustenia nájdete v časti [`tests/README.md`](../tests/README.md) .

## Predchádzajúca lekcia

[Pochopenie agentových návrhových vzorov](../03-agentic-design-patterns/README.md)

## Nasledujúca lekcia

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->