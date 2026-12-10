[![Ako navrhovať dobrých AI agentov](../../../translated_images/sk/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

# Návrhový vzor používania nástrojov

Nástroje sú zaujímavé tým, že rozširujú schopnosti AI agentov. Namiesto obmedzenej množiny akcií môže agent po pridaní nástroja vykonávať širokú škálu činností. V tejto kapitole sa pozrieme na návrhový vzor používania nástrojov, ktorý opisuje, ako môžu AI agenti používať konkrétne nástroje na dosiahnutie svojich cieľov.

## Úvod

V tejto lekcii sa pokúsime odpovedať na nasledujúce otázky:

- Čo je návrhový vzor používania nástrojov?
- Na aké prípady použitia ho možno uplatniť?
- Aké prvky/stavebné bloky sú potrebné na implementáciu návrhového vzoru?
- Čo treba osobitne zohľadniť pri používaní návrhového vzoru používania nástrojov na tvorbu dôveryhodných AI agentov?

## Vzdelávacie ciele

Po dokončení tejto lekcie budete vedieť:

- Definovať návrhový vzor používania nástrojov a jeho účel.
- Identifikovať prípady použitia, v ktorých možno návrhový vzor používania nástrojov uplatniť.
- Porozumieť kľúčovým prvkom potrebným na implementáciu návrhového vzoru.
- Rozpoznať, čo treba zohľadniť pri zabezpečovaní dôveryhodnosti AI agentov používajúcich tento návrhový vzor.

## Čo je návrhový vzor používania nástrojov?

Návrhový vzor **používania nástrojov** sa zameriava na to, aby veľké jazykové modely mohli interagovať s externými nástrojmi a dosahovať konkrétne ciele. Nástroje sú kód, ktorý agent môže spustiť na vykonanie akcií. Nástrojom môže byť jednoduchá funkcia, napríklad kalkulačka, alebo volanie API služby tretej strany, napríklad na zistenie ceny akcií či predpovede počasia. V kontexte AI agentov sú nástroje navrhnuté tak, aby ich agenti spúšťali v reakcii na **volania funkcií vytvorené modelom**.

## Na aké prípady použitia ho možno uplatniť?

AI agenti môžu využívať nástroje na vykonávanie zložitých úloh, získavanie informácií alebo rozhodovanie. Návrhový vzor používania nástrojov sa často používa v scenároch vyžadujúcich dynamickú interakciu s externými systémami, ako sú databázy, webové služby alebo interpretery kódu. Táto schopnosť je užitočná pri rôznych prípadoch použitia vrátane:

- **Dynamické získavanie informácií:** Agenti sa môžu dotazovať externých API alebo databáz a získavať aktuálne údaje (napr. získavanie údajov z databázy SQLite na analýzu alebo získavanie cien akcií či informácií o počasí).
- **Vykonávanie a interpretácia kódu:** Agenti môžu spúšťať kód alebo skripty na riešenie matematických problémov, vytváranie správ alebo vykonávanie simulácií.
- **Automatizácia pracovných postupov:** Automatizácia opakovaných alebo viackrokových pracovných postupov integráciou nástrojov, ako sú plánovače úloh, e-mailové služby alebo dátové kanály.
- **Zákaznícka podpora:** Agenti môžu interagovať so systémami CRM, platformami na správu požiadaviek alebo znalostnými bázami a riešiť otázky používateľov.
- **Tvorba a úprava obsahu:** Agenti môžu pri tvorbe obsahu využívať nástroje, ako sú kontrolátory gramatiky, nástroje na sumarizáciu textu alebo nástroje na hodnotenie bezpečnosti obsahu.

## Aké prvky/stavebné bloky sú potrebné na implementáciu návrhového vzoru používania nástrojov?

Tieto stavebné bloky umožňujú AI agentovi vykonávať širokú škálu úloh. Pozrime sa na kľúčové prvky potrebné na implementáciu návrhového vzoru používania nástrojov:

- **Schémy funkcií/nástrojov**: Podrobné definície dostupných nástrojov vrátane názvu funkcie, účelu, požadovaných parametrov a očakávaných výstupov. Tieto schémy umožňujú modelu LLM pochopiť, aké nástroje sú dostupné a ako vytvárať platné požiadavky.

- **Logika vykonávania funkcií**: Určuje, ako a kedy sa nástroje volajú na základe zámeru používateľa a kontextu konverzácie. Môže zahŕňať plánovacie moduly, smerovacie mechanizmy alebo podmienené postupy, ktoré dynamicky určujú použitie nástrojov.

- **Systém spracovania správ**: Komponenty, ktoré riadia tok konverzácie medzi vstupmi používateľa, odpoveďami modelu LLM, volaniami nástrojov a ich výstupmi.

- **Rámec na integráciu nástrojov**: Infraštruktúra, ktorá prepája agenta s rôznymi nástrojmi, či už ide o jednoduché funkcie alebo zložité externé služby.

- **Spracovanie chýb a validácia**: Mechanizmy na spracovanie zlyhaní pri vykonávaní nástrojov, overovanie parametrov a spracovanie neočakávaných odpovedí.

- **Správa stavu**: Sleduje kontext konverzácie, predchádzajúce interakcie s nástrojmi a trvalé údaje, aby zabezpečila konzistentnosť vo viackolových interakciách.

Ďalej sa podrobnejšie pozrieme na volanie funkcií/nástrojov.
 
### Volanie funkcií/nástrojov

Volanie funkcií je hlavný spôsob, akým umožňujeme veľkým jazykovým modelom (LLM) interagovať s nástrojmi. Pojmy „funkcia“ a „nástroj“ sa často používajú zameniteľne, pretože „funkcie“ (bloky opakovane použiteľného kódu) sú „nástroje“, ktoré agenti používajú na vykonávanie úloh. Aby bolo možné spustiť kód funkcie, model LLM musí porovnať požiadavku používateľa s opisom funkcie. Na tento účel sa modelu LLM odošle schéma obsahujúca opisy všetkých dostupných funkcií. Model LLM potom vyberie najvhodnejšiu funkciu pre danú úlohu a vráti jej názov a argumenty. Vybraná funkcia sa zavolá a jej odpoveď sa odošle späť modelu LLM, ktorý tieto informácie použije na odpoveď na požiadavku používateľa.

Na implementáciu volania funkcií pre agentov budú vývojári potrebovať:

1. Model LLM, ktorý podporuje volanie funkcií
2. Schému obsahujúcu opisy funkcií
3. Kód každej opísanej funkcie

Ako príklad použijeme zistenie aktuálneho času v meste:

1. **Inicializujte model LLM, ktorý podporuje volanie funkcií:**

    Nie všetky modely podporujú volanie funkcií, preto je dôležité overiť, či ho váš model LLM podporuje.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podporuje volanie funkcií. Začneme inicializáciou klienta OpenAI pre rozhranie **Responses API** (stabilný koncový bod `/openai/v1/` — bez potreby `api_version` parametra). 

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
    Túto schému potom odovzdáme predtým vytvorenému klientovi spolu s požiadavkou používateľa na zistenie času v San Franciscu. Dôležité je, že sa vráti **volanie nástroja** a **nie** konečná odpoveď na otázku. Ako už bolo spomenuté, model LLM vráti názov funkcie, ktorú vybral pre danú úlohu, a argumenty, ktoré sa jej odovzdajú.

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

    Keď model LLM vybral funkciu, ktorú treba spustiť, je potrebné implementovať a vykonať kód, ktorý úlohu realizuje.
    Kód na získanie aktuálneho času môžeme implementovať v jazyku Python. Budeme tiež potrebovať kód na extrahovanie názvu a argumentov z response_message na získanie konečného výsledku.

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

Volanie funkcií je základom väčšiny, ak nie všetkých návrhov používania nástrojov agentmi, jeho implementácia od základov však môže byť náročná.
Ako sme sa dozvedeli v [lekcii 2](../../../02-explore-agentic-frameworks) rámce pre agentov nám poskytujú vopred pripravené stavebné bloky na implementáciu používania nástrojov.
 
## Príklady používania nástrojov s rámcami pre agentov

Tu je niekoľko príkladov implementácie návrhového vzoru používania nástrojov pomocou rôznych rámcov pre agentov:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> je open-source rámec AI na tvorbu AI agentov. Zjednodušuje používanie volania funkcií tým, že umožňuje definovať nástroje ako funkcie v jazyku Python s dekorátorom `@tool` Rámec zabezpečuje obojsmernú komunikáciu medzi modelom a vaším kódom. Poskytuje tiež prístup k vopred pripraveným nástrojom, ako sú File Search a Code Interpreter, prostredníctvom `FoundryChatClient`.

Nasledujúci diagram znázorňuje proces volania funkcií v rámci Microsoft Agent Framework:

![volanie funkcií](../../../translated_images/sk/functioncalling-diagram.a84006fc287f6014.webp)

V rámci Microsoft Agent Framework sú nástroje definované ako funkcie s dekorátorom. Funkciu `get_current_time` ktorú sme videli skôr, môžeme zmeniť na nástroj pomocou dekorátora `@tool` Rámec automaticky serializuje funkciu a jej parametre a vytvorí schému na odoslanie modelu LLM.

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

Nástroje nemusia byť funkciami vo vašom vlastnom kóde. Server podporujúci Model Context Protocol (MCP, ktorému sa venuje [lekcia 11](../11-agentic-protocols/README.md)) publikuje svoje nástroje spolu s ich schémami a rámec ich dokáže načítať rovnakým spôsobom, akým serializuje funkciu s dekorátorom. `MCPStreamableHTTPTool` sa k takémuto serveru pripája cez HTTP, načíta schémy nástrojov a ponúkne ich modelu spolu s lokálnymi nástrojmi.

Príklad nižšie používa server na vyhľadávanie na webe, ktorý prevádzkuje <a href="https://keenable.ai" target="_blank">Keenable</a>. Možno ho používať bezplatne bez účtu alebo kľúča API (počet požiadaviek je obmedzený podľa IP adresy), takže potrebujete len prihlasovacie údaje pre svoj model. Rovnako ako pri každom vzdialenom nástroji sa dotazy vytvorené modelom odosielajú tomuto serveru.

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

Server publikuje dva nástroje, `search_web_pages` a `fetch_page_content`. Keď otázka vyžaduje aktuálne informácie, model zavolá `search_web_pages`, získa názvy, URL adresy a úryvky textu a na ich základe vytvorí odpoveď. Ide o rovnaký cyklus ako v príklade `get_current_time` uvedenom vyššie.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) je spravovaná služba, nie ďalší rámec pre agentov. Záleží na tom, kde sa nástroj vykonáva: Foundry vykonáva hostované nástroje, ako je Code Interpreter, zatiaľ čo vlastné volanie funkcie musí vykonať vaša aplikácia a vrátiť jeho výsledok. Konverzácia môže uchovávať históriu jednotlivých interakcií; klasické API thread/run nie je potrebné.

Predstavte si obchodného analytika v spoločnosti Contoso. Lokálna funkcia by mohla získať schválené údaje o predaji. Hostovaný nástroj by ich následne mohol analyzovať bez spúšťania kódu vytvoreného modelom na pracovnej stanici analytika.

![Agentická služba v praxi](../../../translated_images/sk/agent-service-in-action.34fb465c9a84659e.webp)

Nasledujúci príklad izoluje krok analýzy pomocou syntetických údajov. Volá projektové Responses API priamo, bez vytvorenia trvalého agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vyžaduje podporovaný model a región a môže byť spoplatnený samostatným poplatkom za kontajner. Pre notebook k tejto lekcii **nie je** potrebný.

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

## Čo treba osobitne zohľadniť pri používaní návrhového vzoru používania nástrojov na tvorbu dôveryhodných AI agentov?

Častou obavou pri SQL dynamicky generovanom modelmi LLM je bezpečnosť, najmä riziko útoku SQL injection alebo škodlivých činností, ako je odstránenie databázy alebo neoprávnená manipulácia s ňou. Hoci sú tieto obavy oprávnené, možno ich účinne zmierniť správnym nastavením prístupových oprávnení k databáze. Vo väčšine databáz to znamená nastaviť prístup iba na čítanie. V databázových službách, ako sú PostgreSQL alebo Azure SQL, by sa mala aplikácii priradiť rola iba na čítanie (SELECT) s príslušným oprávnením.

Spustenie aplikácie v bezpečnom prostredí ďalej zvyšuje ochranu. V podnikových scenároch sa údaje zvyčajne extrahujú a transformujú z prevádzkových systémov do databázy alebo dátového skladu iba na čítanie s používateľsky prívetivou schémou. Tento prístup zabezpečuje, že údaje sú chránené a optimalizované z hľadiska výkonu a dostupnosti a že aplikácia má obmedzený prístup iba na čítanie.

## Ukážkový kód

Dokončite [nastavenie notebooku Foundry](../00-course-setup/README.md#verify-your-setup). Notebook v jazyku Python používa lokálne funkcie nástrojov; nepotrebuje vzdialený server nástrojov ani kľúč API modelu.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Máte ďalšie otázky o návrhových vzoroch používania nástrojov?

Pripojte sa ku komunite [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o AI agentoch.

## Ďalšie zdroje

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prehľad Microsoft Agent Framework</a>

## Základné overenie funkčnosti tohto agenta (Voliteľné)

Keď sa naučíte nasadzovať agentov v [lekcii 16](../16-deploying-scalable-agents/README.md), môžete základným testom overiť agenta z tejto lekcie `TravelToolAgent` (stále volá svoje nástroje a odpovedá?) pomocou [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Pozrite si [`tests/README.md`](../tests/README.md) kde nájdete postup spustenia.

## Predchádzajúca lekcia

[Pochopenie návrhových vzorov pre agentov](../03-agentic-design-patterns/README.md)

## Nasledujúca lekcia

[Agentické RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->