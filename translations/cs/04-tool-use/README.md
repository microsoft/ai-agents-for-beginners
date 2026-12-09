[![Jak navrhovat dobré agenty AI](../../../translated_images/cs/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Návrhový vzor používání nástrojů

Nástroje jsou zajímavé, protože agentům AI umožňují širší škálu schopností. Místo omezené sady akcí, které může agent provádět, mu přidání nástroje umožní provádět širokou škálu činností. V této kapitole se podíváme na návrhový vzor používání nástrojů, který popisuje, jak mohou agenti AI používat konkrétní nástroje k dosažení svých cílů.

## Úvod

V této lekci hledáme odpovědi na následující otázky:

- Co je návrhový vzor používání nástrojů?
- Pro jaké případy použití se hodí?
- Jaké jsou prvky/a stavební bloky potřebné k implementaci tohoto návrhového vzoru?
- Na co je třeba zvlášť dbát při používání návrhového vzoru používání nástrojů k vytváření důvěryhodných agentů AI?

## Cíle výuky

Po dokončení této lekce budete umět:

- Definovat návrhový vzor používání nástrojů a jeho účel.
- Určit případy použití, pro které se hodí návrhový vzor používání nástrojů.
- Porozumět klíčovým prvkům potřebným k implementaci tohoto návrhového vzoru.
- Rozpoznat, na co je třeba dbát, aby byli agenti AI využívající tento návrhový vzor důvěryhodní.

## Co je návrhový vzor používání nástrojů?

Návrhový vzor **používání nástrojů** se zaměřuje na to, aby LLM mohly komunikovat s externími nástroji a dosahovat konkrétních cílů. Nástroje jsou kód, který může agent spustit, aby provedl určité akce. Nástrojem může být jednoduchá funkce, například kalkulačka, nebo volání rozhraní API služby třetí strany, například pro zjištění ceny akcií či předpovědi počasí. V kontextu agentů AI jsou nástroje navrženy tak, aby je agenti spouštěli v reakci na **volání funkcí vygenerovaná modelem**.

## Pro jaké případy použití se hodí?

Agenti AI mohou využívat nástroje k plnění složitých úkolů, získávání informací nebo rozhodování. Návrhový vzor používání nástrojů se často používá v situacích, které vyžadují dynamickou interakci s externími systémy, jako jsou databáze, webové služby nebo interpretery kódu. Tato schopnost se hodí pro řadu různých případů použití, například:

- **Dynamické získávání informací:** Agenti mohou dotazovat externí rozhraní API nebo databáze a získávat aktuální data (např. dotazování databáze SQLite pro analýzu dat, získávání cen akcií nebo informací o počasí).
- **Spouštění a interpretace kódu:** Agenti mohou spouštět kód nebo skripty k řešení matematických úloh, generování sestav nebo provádění simulací.
- **Automatizace pracovních postupů:** Automatizace opakujících se nebo vícestupňových pracovních postupů pomocí integrace nástrojů, jako jsou plánovače úloh, e-mailové služby nebo datové kanály.
- **Zákaznická podpora:** Agenti mohou komunikovat se systémy CRM, platformami pro správu požadavků nebo znalostními bázemi a řešit dotazy uživatelů.
- **Tvorba a úpravy obsahu:** Agenti mohou při tvorbě obsahu využívat nástroje, jako jsou kontroly gramatiky, sumarizátory textu nebo nástroje pro vyhodnocování bezpečnosti obsahu.

## Jaké jsou prvky/a stavební bloky potřebné k implementaci návrhového vzoru používání nástrojů?

Tyto stavební bloky umožňují agentovi AI provádět širokou škálu úloh. Podívejme se na klíčové prvky potřebné k implementaci návrhového vzoru používání nástrojů:

- **Schémata/funkcí/nástrojů**: Podrobné definice dostupných nástrojů, včetně názvu funkce, účelu, povinných parametrů a očekávaných výstupů. Díky těmto schématům LLM rozumí tomu, jaké nástroje jsou k dispozici a jak sestavit platné požadavky.

- **Logika spouštění funkcí**: Určuje, jak a kdy se nástroje volají na základě záměru uživatele a kontextu konverzace. Může zahrnovat plánovací moduly, mechanismy směrování nebo podmíněné větvení, které dynamicky rozhoduje o použití nástrojů.

- **Systém zpracování zpráv**: Komponenty, které řídí průběh konverzace mezi vstupy uživatele, odpověďmi LLM, voláními nástrojů a výstupy nástrojů.

- **Rámec pro integraci nástrojů**: Infrastruktura, která propojuje agenta s různými nástroji, ať už jde o jednoduché funkce, nebo složité externí služby.

- **Zpracování chyb a ověřování**: Mechanismy pro řešení selhání při spouštění nástrojů, ověřování parametrů a správu neočekávaných odpovědí.

- **Správa stavu**: Sleduje kontext konverzace, předchozí interakce s nástroji a trvalá data, aby zajistila konzistenci v průběhu konverzace s více tahy.

Dále se podrobněji podíváme na volání/funkcí/nástrojů.
 
### Volání/funkcí/nástrojů

Volání funkcí je hlavním způsobem, jak umožňujeme velkým jazykovým modelům (LLM) komunikovat s nástroji. Výrazy „funkce“ a „nástroj“ se často používají zaměnitelně, protože „funkce“ (bloky opakovaně použitelného kódu) jsou „nástroje“, které agenti používají k plnění úkolů. Aby bylo možné spustit kód funkce, musí LLM porovnat požadavek uživatele s popisem funkce. Za tímto účelem se LLM odešle schéma obsahující popisy všech dostupných funkcí. LLM pak vybere nejvhodnější funkci pro daný úkol a vrátí její název a argumenty. Vybraná funkce se spustí a její odpověď se odešle zpět LLM, které tyto informace použije k vyřízení požadavku uživatele.

Vývojáři, kteří chtějí implementovat volání funkcí pro agenty, budou potřebovat:

1. Model LLM podporující volání funkcí
2. Schéma obsahující popisy funkcí
3. Kód každé popsané funkce

Pro ilustraci použijme příklad zjištění aktuálního času v určitém městě:

1. **Inicializace LLM podporujícího volání funkcí:**

    Volání funkcí nepodporují všechny modely, proto je důležité ověřit, zda jej podporuje LLM, který používáte.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podporuje volání funkcí. Začneme inicializací klienta OpenAI pro Azure OpenAI **Responses API** (pomocí stabilního `/openai/v1/` koncového bodu – bez `api_version` nutnosti). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Vytvoření schématu funkce**:

    Dále definujeme schéma JSON obsahující název funkce, popis její činnosti a názvy a popisy jejích parametrů.
    Poté toto schéma předáme dříve vytvořenému klientovi spolu s požadavkem uživatele na zjištění času v San Franciscu. Důležité je, že se vrací **volání nástroje,** nikoli **konečná** odpověď na otázku. Jak už bylo uvedeno, LLM vrátí název funkce, kterou pro daný úkol vybralo, a argumenty, které se jí předají.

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
  
1. **Kód funkce potřebný k provedení úkolu:**

    Jakmile LLM vybere funkci, kterou je třeba spustit, je nutné implementovat a vykonat kód, který úkol provede.
    V Pythonu můžeme implementovat kód pro zjištění aktuálního času. Také bude třeba napsat kód, který získá název a argumenty z response_message a získá konečný výsledek.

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

Volání funkcí je základem většiny, ne-li všech návrhů agentů využívajících nástroje. Implementace od začátku však může být někdy náročná.
Jak jsme se dozvěděli v [lekci 2](../../../02-explore-agentic-frameworks) agentní frameworky nám poskytují předpřipravené stavební bloky pro implementaci používání nástrojů.
 
## Příklady použití nástrojů s agentními frameworky

Zde je několik příkladů implementace návrhového vzoru používání nástrojů pomocí různých agentních frameworků:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> je open-source framework AI pro vytváření agentů AI. Zjednodušuje používání volání funkcí tím, že umožňuje definovat nástroje jako funkce Pythonu s dekorátorem `@tool` . Framework zajišťuje obousměrnou komunikaci mezi modelem a vaším kódem. Poskytuje také přístup k předpřipraveným nástrojům, jako jsou File Search a Code Interpreter, prostřednictvím `FoundryChatClient`.

Následující diagram znázorňuje proces volání funkcí pomocí Microsoft Agent Framework:

![volání funkcí](../../../translated_images/cs/functioncalling-diagram.a84006fc287f6014.webp)

V Microsoft Agent Framework se nástroje definují jako funkce s dekorátorem. Dříve uvedenou `get_current_time` funkci můžeme převést na nástroj pomocí dekorátoru `@tool` . Framework automaticky serializuje funkci a její parametry a vytvoří schéma, které se odešle LLM.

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

#### Nástroje ze serveru MCP

Nástroji nemusí být funkce ve vašem vlastním kódu. Server, který podporuje Model Context Protocol ((MCP, který jsme probírali v [lekci 11](../11-agentic-protocols/README.md)) ), publikuje své nástroje spolu s jejich schématy. Framework je pak může načíst stejně jako serializuje funkci s dekorátorem. `MCPStreamableHTTPTool` se přes HTTP připojí k takovému serveru, načte schémata nástrojů a nabídne je modelu spolu s případnými místními nástroji.

Následující příklad používá server pro vyhledávání na webu, který provozuje <a href="https://keenable.ai" target="_blank">Keenable</a>. Je zdarma a lze jej používat bez účtu nebo klíče API (počet požadavků je omezený podle IP adresy), takže potřebujete pouze přihlašovací údaje pro svůj model. Stejně jako u každého vzdáleného nástroje se dotazy vytvořené modelem odesílají na tento server.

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

Server publikuje dva nástroje, `search_web_pages` a `fetch_page_content`. Když otázka vyžaduje aktuální informace, model zavolá `search_web_pages`, získá názvy, adresy URL a úryvky textu a sestaví z nich odpověď. Jde o stejný postup jako v `get_current_time` příkladu výše.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) je spravovaná služba, nikoli druhý agentní framework. Záleží na tom, kde se nástroj spouští: Foundry spouští hostované nástroje, například Code Interpreter, zatímco vlastní volání funkce musí spustit vaše aplikace a vrátit jeho výsledek. Konverzace může uchovávat historii napříč jednotlivými tahy; klasické rozhraní API thread/run není potřeba.

Představte si analytika prodeje ve společnosti Contoso. Místní funkce by mohla načíst autorizované údaje o prodeji. Hostovaný nástroj by pak mohl tyto údaje analyzovat, aniž by na pracovní stanici analytika spouštěl kód vygenerovaný modelem.

![Agentní služba v akci](../../../translated_images/cs/agent-service-in-action.34fb465c9a84659e.webp)

Následující příklad se zaměřuje na analytický krok a používá syntetické údaje. Volá přímo Responses API projektu, aniž by vytvářel trvalého agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vyžaduje podporovaný model a oblast a mohou se za něj účtovat samostatné poplatky za kontejner. Pro tento **není** notebook k lekci potřeba.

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

## Na co je třeba dbát při používání návrhového vzoru používání nástrojů k vytváření důvěryhodných agentů AI?

Častým problémem při dynamickém generování SQL pomocí LLM je zabezpečení, zejména riziko SQL injection nebo škodlivých akcí, jako je odstranění či manipulace s databází. Tyto obavy jsou oprávněné, lze je však účinně zmírnit správným nastavením přístupových oprávnění k databázi. U většiny databází to znamená nastavit databázi jako určenou pouze pro čtení. U databázových služeb, jako jsou PostgreSQL nebo Azure SQL, by aplikaci měla být přiřazena role (SELECT) určená pouze pro čtení.

Další ochranu zajistí spuštění aplikace v zabezpečeném prostředí. V podnikových scénářích se data obvykle extrahují a transformují z provozních systémů do databáze nebo datového skladu určených pouze pro čtení, které mají přehledné schéma. Tento přístup zajišťuje zabezpečení dat, jejich optimalizaci z hlediska výkonu a dostupnosti a omezený přístup aplikace pouze pro čtení.

## Ukázkové kódy

Dokončete nastavení [notebooku Foundry](../00-course-setup/README.md#verify-your-setup). Notebook Pythonu používá místní funkce nástrojů; nepotřebuje vzdálený server nástrojů ani klíč API modelu.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Máte další otázky k návrhovým vzorům používání nástrojů?

Připojte se na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky o agentech AI.

## Další zdroje

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Přehled Microsoft Agent Framework</a>

## Testování tohoto agenta (Nepovinné)

Poté, co se v [lekci 16](../16-deploying-scalable-agents/README.md)naučíte nasazovat agenty, můžete otestovat, zda tento agent z lekce `TravelToolAgent` (stále volá své nástroje a odpovídá,) pomocí [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Pokyny ke spuštění najdete v [`tests/README.md`](../tests/README.md) .

## Předchozí lekce

[Porozumění agentním návrhovým vzorům](../03-agentic-design-patterns/README.md)

## Následující lekce

[Agentní RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->