[![Come progettare buoni agenti IA](../../../translated_images/it/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# Pattern di progettazione: uso degli strumenti

Gli strumenti sono interessanti perché consentono agli agenti IA di disporre di una gamma più ampia di capacità. Invece di avere a disposizione un insieme limitato di azioni, aggiungendo uno strumento l’agente può eseguire un’ampia gamma di azioni. In questo capitolo esamineremo il pattern di progettazione dell’uso degli strumenti, che descrive come gli agenti IA possono usare strumenti specifici per raggiungere i propri obiettivi.

## Introduzione

In questa lezione cercheremo di rispondere alle seguenti domande:

- Che cos’è il pattern di progettazione dell’uso degli strumenti?
- A quali casi d’uso si può applicare?
- Quali sono gli elementi/e i componenti necessari per implementare il pattern di progettazione?
- Quali considerazioni particolari occorre tenere presenti per creare agenti IA affidabili con il pattern di progettazione dell’uso degli strumenti?

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- definire il pattern di progettazione dell’uso degli strumenti e il suo scopo.
- individuare i casi d’uso a cui è applicabile il pattern di progettazione dell’uso degli strumenti.
- comprendere gli elementi chiave necessari per implementare il pattern di progettazione.
- riconoscere le considerazioni necessarie per garantire l’affidabilità degli agenti IA che usano questo pattern di progettazione.

## Che cos’è il pattern di progettazione dell’uso degli strumenti?

Il **pattern di progettazione dell’uso degli strumenti** si concentra sulla possibilità per gli LLM di interagire con strumenti esterni per raggiungere obiettivi specifici. Gli strumenti sono codice che un agente può eseguire per compiere determinate azioni. Uno strumento può essere una semplice funzione, come una calcolatrice, oppure una chiamata API a un servizio di terze parti, ad esempio per consultare le quotazioni azionarie o le previsioni meteo. Nel contesto degli agenti IA, gli strumenti sono progettati per essere eseguiti dagli agenti in risposta a **chiamate di funzione generate dal modello**.

## A quali casi d’uso si può applicare?

Gli agenti IA possono utilizzare gli strumenti per completare attività complesse, recuperare informazioni o prendere decisioni. Il pattern di progettazione dell’uso degli strumenti viene spesso utilizzato in situazioni che richiedono un’interazione dinamica con sistemi esterni, come database, servizi Web o interpreti di codice. Questa capacità è utile in diversi casi d’uso, tra cui:

- **Recupero dinamico delle informazioni:** Gli agenti possono interrogare API o database esterni per recuperare dati aggiornati (ad esempio, interrogare un database SQLite per analizzare i dati o recuperare quotazioni azionarie e informazioni meteo).
- **Esecuzione e interpretazione del codice:** Gli agenti possono eseguire codice o script per risolvere problemi matematici, generare report o effettuare simulazioni.
- **Automazione dei flussi di lavoro:** Automatizzare flussi di lavoro ripetitivi o articolati in più fasi integrando strumenti come pianificatori di attività, servizi di posta elettronica o pipeline di dati.
- **Supporto clienti:** Gli agenti possono interagire con sistemi CRM, piattaforme di gestione dei ticket o basi di conoscenza per rispondere alle richieste degli utenti.
- **Creazione e modifica di contenuti:** Gli agenti possono utilizzare strumenti come correttori grammaticali, riepilogatori di testo o valutatori della sicurezza dei contenuti per assistere nelle attività di creazione dei contenuti.

## Quali sono gli elementi/e i componenti necessari per implementare il pattern di progettazione dell’uso degli strumenti?

Questi componenti consentono all’agente IA di svolgere un’ampia gamma di attività. Esaminiamo gli elementi chiave necessari per implementare il pattern di progettazione dell’uso degli strumenti:

- **Schemi delle funzioni/e degli strumenti**: Definizioni dettagliate degli strumenti disponibili, che includono il nome della funzione, lo scopo, i parametri obbligatori e i risultati previsti. Questi schemi consentono all’LLM di capire quali strumenti sono disponibili e come formulare richieste valide.

- **Logica di esecuzione delle funzioni**: Determina come e quando richiamare gli strumenti in base all’intento dell’utente e al contesto della conversazione. Può includere moduli di pianificazione, meccanismi di instradamento o flussi condizionali che determinano dinamicamente l’uso degli strumenti.

- **Sistema di gestione dei messaggi**: Componenti che gestiscono il flusso della conversazione tra gli input dell’utente, le risposte dell’LLM, le chiamate agli strumenti e i risultati degli strumenti.

- **Framework di integrazione degli strumenti**: Infrastruttura che connette l’agente a vari strumenti, che siano semplici funzioni o servizi esterni complessi.

- **Gestione degli errori e convalida**: Meccanismi per gestire gli errori durante l’esecuzione degli strumenti, convalidare i parametri e gestire le risposte impreviste.

- **Gestione dello stato**: Tiene traccia del contesto della conversazione, delle interazioni precedenti con gli strumenti e dei dati persistenti per garantire la coerenza nelle conversazioni con più turni.

Ora esaminiamo più nel dettaglio le chiamate di funzione/e agli strumenti.
 
### Chiamate di funzione/e agli strumenti

Le chiamate di funzione sono il metodo principale per consentire ai modelli linguistici di grandi dimensioni ((LLM)) di interagire con gli strumenti. Spesso vedrai usare «funzione» e «strumento» in modo intercambiabile, perché le «funzioni» (sono blocchi di codice riutilizzabili) che gli agenti usano come «strumenti» per svolgere le attività. Per poter eseguire il codice di una funzione, un LLM deve confrontare la richiesta dell’utente con la descrizione della funzione. A tale scopo, all’LLM viene inviato uno schema contenente le descrizioni di tutte le funzioni disponibili. L’LLM seleziona quindi la funzione più adatta all’attività e ne restituisce il nome e gli argomenti. La funzione selezionata viene eseguita e la sua risposta viene inviata all’LLM, che usa le informazioni per rispondere alla richiesta dell’utente.

Per implementare le chiamate di funzione negli agenti, gli sviluppatori avranno bisogno di:

1. un modello LLM che supporti le chiamate di funzione
2. uno schema contenente le descrizioni delle funzioni
3. il codice per ciascuna funzione descritta

Usiamo l’esempio di come ottenere l’ora corrente in una città per illustrare il procedimento:

1. **Inizializzare un LLM che supporti le chiamate di funzione:**

    Non tutti i modelli supportano le chiamate di funzione, quindi è importante verificare che l’LLM in uso le supporti.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> supporta le chiamate di funzione. Possiamo iniziare creando il client OpenAI per Azure OpenAI **Responses API** (l’endpoint stabile `/openai/v1/` senza `api_version` necessità). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Creare uno schema di funzione**:

    Poi definiremo uno schema JSON che contiene il nome della funzione, una descrizione di ciò che fa e i nomi e le descrizioni dei parametri della funzione.
    Useremo quindi questo schema e lo passeremo al client creato in precedenza, insieme alla richiesta dell’utente di trovare l’ora a San Francisco. È importante notare che viene restituita una **chiamata a uno strumento** , non **la** risposta finale alla domanda. Come già detto, l’LLM restituisce il nome della funzione che ha selezionato per l’attività e gli argomenti che le verranno passati.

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
  
1. **Il codice della funzione necessario per svolgere l’attività:**

    Ora che l’LLM ha scelto la funzione da eseguire, occorre implementare ed eseguire il codice che svolge l’attività.
    Possiamo implementare in Python il codice per ottenere l’ora corrente. Dovremo anche scrivere il codice per estrarre il nome e gli argomenti da response_message per ottenere il risultato finale.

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

Le chiamate di funzione sono alla base della maggior parte, se non di tutti, i modelli di progettazione per l’uso degli strumenti negli agenti; tuttavia, implementarle da zero può talvolta essere difficile.
Come abbiamo imparato nella [Lezione 2](../../../02-explore-agentic-frameworks) i framework per agenti offrono componenti predefiniti per implementare l’uso degli strumenti.
 
## Esempi di uso degli strumenti con framework per agenti

Ecco alcuni esempi di come implementare il pattern di progettazione dell’uso degli strumenti con diversi framework per agenti:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> è un framework IA open source per la creazione di agenti IA. Semplifica l’uso delle chiamate di funzione consentendo di definire gli strumenti come funzioni Python con il `@tool` decoratore. Il framework gestisce la comunicazione bidirezionale tra il modello e il codice. Inoltre, offre accesso a strumenti predefiniti come File Search e Code Interpreter tramite `FoundryChatClient`.

Il diagramma seguente illustra il processo di chiamata di funzione con Microsoft Agent Framework:

![chiamate di funzione](../../../translated_images/it/functioncalling-diagram.a84006fc287f6014.webp)

In Microsoft Agent Framework, gli strumenti vengono definiti come funzioni decorate. Possiamo trasformare la `get_current_time` funzione vista in precedenza in uno strumento usando il `@tool` decoratore. Il framework serializza automaticamente la funzione e i suoi parametri, creando lo schema da inviare all’LLM.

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

#### Strumenti da un server MCP

Gli strumenti non devono necessariamente essere funzioni definite nel proprio codice. Un server che implementa il Model Context Protocol ((MCP, descritto nella [Lezione 11](../11-agentic-protocols/README.md)) ) pubblica i propri strumenti insieme ai relativi schemi; il framework può caricarli nello stesso modo in cui serializza una funzione decorata. `MCPStreamableHTTPTool` si connette a un server di questo tipo tramite HTTP, legge gli schemi degli strumenti e li mette a disposizione del modello insieme agli eventuali strumenti locali.

L’esempio seguente usa il server di ricerca sul Web ospitato da <a href="https://keenable.ai" target="_blank">Keenable</a>. È gratuito e non richiede un account né una chiave API (le richieste sono soggette a limiti di frequenza per indirizzo IP), quindi le uniche credenziali necessarie sono quelle del modello. Come per qualsiasi strumento remoto, le query formulate dal modello vengono inviate a quel server.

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

Il server pubblica due strumenti, `search_web_pages` e `fetch_page_content`. Quando una domanda richiede informazioni aggiornate, il modello chiama `search_web_pages`, riceve titoli, URL e brevi estratti di testo e formula la risposta basandosi su di essi, seguendo lo stesso ciclo dell’ `get_current_time` esempio precedente.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) è un servizio gestito, non un secondo framework per agenti. È importante dove viene eseguito uno strumento: Foundry esegue strumenti ospitati, come Code Interpreter, mentre l’applicazione deve eseguire le chiamate a funzioni personalizzate e restituirne i risultati. Una conversazione può memorizzare la cronologia tra un turno e l’altro; la classica API thread/run non è necessaria.

Immagina un analista delle vendite presso Contoso. Una funzione locale potrebbe recuperare i dati di vendita autorizzati. Uno strumento ospitato potrebbe poi analizzare quei dati senza eseguire codice generato dal modello sulla workstation dell’analista.

![Il servizio agentico in azione](../../../translated_images/it/agent-service-in-action.34fb465c9a84659e.webp)

L’esempio seguente isola la fase di analisi usando dati sintetici. Chiama direttamente la Responses API del progetto senza creare un agente persistente. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) richiede un modello e un’area geografica supportati e può comportare un costo aggiuntivo per il contenitore. Non è **necessario** per il notebook della lezione.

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

## Quali considerazioni particolari occorre tenere presenti per creare agenti IA affidabili con il pattern di progettazione dell’uso degli strumenti?

Una preoccupazione comune riguardo alle query SQL generate dinamicamente dagli LLM è la sicurezza, in particolare il rischio di SQL injection o di azioni dannose, come eliminare o manomettere il database. Queste preoccupazioni sono legittime, ma si possono mitigare efficacemente configurando correttamente le autorizzazioni di accesso al database. Per la maggior parte dei database, ciò significa configurare il database in sola lettura. Per servizi di database come PostgreSQL o Azure SQL, all’app va assegnato un ruolo (SELECT) di sola lettura.

Eseguire l’app in un ambiente sicuro aumenta ulteriormente la protezione. Negli scenari aziendali, i dati vengono in genere estratti dai sistemi operativi, trasformati e inseriti in un database di sola lettura o in un data warehouse con uno schema di facile utilizzo. Questo approccio garantisce che i dati siano sicuri e ottimizzati per le prestazioni e l’accessibilità e che l’app disponga di un accesso limitato in sola lettura.

## Codice di esempio

Completa la [configurazione del notebook Foundry](../00-course-setup/README.md#verify-your-setup). Il notebook Python usa funzioni di strumenti locali; non richiede un server di strumenti remoto né una chiave API del modello.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Hai altre domande sui pattern di progettazione dell’uso degli strumenti?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle ore di ricevimento e trovare risposte alle tue domande sugli agenti IA.

## Risorse aggiuntive

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop sul servizio Azure AI Agents</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop multi-agente Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Panoramica di Microsoft Agent Framework</a>

## Test rapido di questo agente (Facoltativo)

Dopo aver imparato a distribuire gli agenti nella [Lezione 16](../16-deploying-scalable-agents/README.md), puoi eseguire un test rapido dell’agente di questa lezione per verificare `TravelToolAgent` (se continua a chiamare i propri strumenti e a rispondere?) con [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) per sapere come eseguirlo.

## Lezione precedente

[Comprendere i pattern di progettazione agentica](../03-agentic-design-patterns/README.md)

## Lezione successiva

[RAG agentico](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->