[![Esplorare i Framework per Agent AI](../../../translated_images/it/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Fai clic sull'immagine sopra per vedere il video di questa lezione)_

# Esplora i Framework per Agent AI

I framework per agent AI sono piattaforme software progettate per semplificare la creazione, il deployment e la gestione di agent AI. Questi framework forniscono agli sviluppatori componenti predefiniti, astrazioni e strumenti che facilitano lo sviluppo di sistemi AI complessi.

Questi framework aiutano gli sviluppatori a concentrarsi sugli aspetti unici delle loro applicazioni fornendo approcci standardizzati alle sfide comuni nello sviluppo di agent AI. Migliorano scalabilità, accessibilità ed efficienza nella costruzione di sistemi AI.

## Introduzione 

Questa lezione coprirà:

- Cosa sono i Framework per Agent AI e cosa permettono agli sviluppatori di realizzare?
- Come i team possono usarli per prototipare rapidamente, iterare e migliorare le capacità del loro agent?
- Quali sono le differenze tra i framework e gli strumenti creati da Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e il <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrare direttamente i miei strumenti esistenti dell'ecosistema Azure o ho bisogno di soluzioni autonome?
- Cos'è Microsoft Foundry Agent Service e come mi aiuta?
- Quali tipi di agent Microsoft si adattano alle tue esigenze, e come cambia il runtime il Microsoft Copilot harness (preview)?

## Obiettivi di apprendimento

Gli obiettivi di questa lezione sono aiutarti a comprendere:

- Il ruolo dei Framework per Agent AI nello sviluppo AI.
- Come sfruttare i Framework per Agent AI per costruire agent intelligenti.
- Le capacità chiave abilitate dai Framework per Agent AI.
- Le differenze tra Microsoft Agent Framework e Microsoft Foundry Agent Service.
- Come scegliere i tipi di agent Microsoft in base a chi gestisce l'orchestrazione e il runtime, e distinguere un tipo di agent dal Microsoft Copilot harness (preview).

## Cosa sono i Framework per Agent AI e cosa permettono agli sviluppatori di fare?

I Framework AI tradizionali possono aiutarti a integrare l'AI nelle tue applicazioni e migliorarle nei seguenti modi:

- **Personalizzazione**: l’AI può analizzare il comportamento e le preferenze degli utenti per fornire raccomandazioni, contenuti ed esperienze personalizzate.
Esempio: servizi di streaming come Netflix usano l’AI per suggerire film e show basandosi sulla cronologia di visione, aumentando l’interesse e la soddisfazione dell’utente.
- **Automazione ed efficienza**: l’AI può automatizzare compiti ripetitivi, snellire i flussi di lavoro e migliorare l’efficienza operativa.
Esempio: app di assistenza clienti usano chatbot AI per gestire richieste comuni, riducendo i tempi di risposta e liberando agenti umani per problemi più complessi.
- **Miglioramento dell’esperienza utente**: l’AI può migliorare l’esperienza utente globale fornendo funzionalità intelligenti come riconoscimento vocale, elaborazione del linguaggio naturale e testo predittivo.
Esempio: assistenti virtuali come Siri e Google Assistant usano l’AI per comprendere e rispondere ai comandi vocali, facilitando l’interazione con i dispositivi.

### Sembra tutto fantastico, vero? Allora perché c’è bisogno del Framework per Agent AI?

I framework per agent AI rappresentano qualcosa di più dei semplici framework AI. Sono progettati per abilitare la creazione di agent intelligenti che possono interagire con utenti, altri agent e l’ambiente per raggiungere obiettivi specifici. Questi agent possono mostrare comportamenti autonomi, prendere decisioni e adattarsi a condizioni mutevoli. Vediamo alcune delle capacità chiave abilitate dai Framework per Agent AI:

- **Collaborazione e coordinamento degli agent**: permettono la creazione di più agent AI che possono lavorare insieme, comunicare e coordinarsi per risolvere compiti complessi.
- **Automazione e gestione dei compiti**: forniscono meccanismi per automatizzare flussi di lavoro multi-step, delega di compiti e gestione dinamica dei compiti tra agent.
- **Comprensione contestuale e adattamento**: dotano gli agent della capacità di comprendere il contesto, adattarsi a ambienti mutevoli e prendere decisioni basate su informazioni in tempo reale.

In sintesi, gli agent permettono di fare di più, portare l'automazione a un livello superiore, creare sistemi più intelligenti che possono adattarsi e imparare dall’ambiente.

## Come prototipare rapidamente, iterare e migliorare le capacità degli agent?

Questo è un ambito in rapido sviluppo, ma ci sono alcune cose comuni alla maggior parte dei Framework per Agent AI che possono aiutarti a prototipare e iterare velocemente, ovvero componenti modulari, strumenti collaborativi e apprendimento in tempo reale. Approfondiamo:

- **Usa componenti modulari**: gli SDK AI offrono componenti pre-costruiti come connettori AI e di memoria, chiamate a funzioni tramite linguaggio naturale o plugin di codice, template di prompt e altro.
- **Sfrutta strumenti collaborativi**: progetta agent con ruoli e compiti specifici, permettendo loro di testare e perfezionare flussi di lavoro collaborativi.
- **Impara in tempo reale**: implementa cicli di feedback in cui gli agent apprendono dalle interazioni e adattano dinamicamente il loro comportamento.

### Usa componenti modulari

SDK come Microsoft Agent Framework offrono componenti predefiniti quali connettori AI, definizioni di strumenti e gestione agent.

**Come i team possono usarli**: i team possono assemblare rapidamente questi componenti per creare un prototipo funzionale senza partire da zero, consentendo sperimentazioni e iterazioni rapide.

**Come funziona in pratica**: puoi usare un parser predefinito per estrarre informazioni dall’input utente, un modulo di memoria per memorizzare e recuperare dati e un generatore di prompt per interagire con gli utenti, tutto senza dover costruire questi componenti da zero.

**Codice di esempio**. Vediamo un esempio di come puoi usare Microsoft Agent Framework con `FoundryChatClient` per far rispondere il modello all’input utente con chiamate a strumenti:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Ciò che si può vedere da questo esempio è come sfruttare un parser predefinito per estrarre informazioni chiave dall’input utente, come origine, destinazione e data di una richiesta di prenotazione volo. Questo approccio modulare ti permette di concentrarti sulla logica ad alto livello.

### Sfrutta strumenti collaborativi

Framework come Microsoft Agent Framework facilitano la creazione di agent multipli che possono lavorare insieme.

**Come i team possono usarli**: i team possono progettare agent con ruoli e compiti specifici, permettendo di testare e affinare flussi di lavoro collaborativi e migliorare l’efficienza generale del sistema.

**Come funziona in pratica**: puoi creare un team di agent dove ogni agent ha una funzione specializzata, come recupero dati, analisi o presa di decisioni. Questi agent possono comunicare e condividere informazioni per raggiungere un obiettivo comune, come rispondere a una domanda utente o completare un compito.

**Codice di esempio (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Ciò che vediamo nel codice precedente è come creare un compito che coinvolge più agent che lavorano insieme per analizzare dati. Ogni agent svolge una funzione specifica e il compito viene eseguito coordinando gli agent per raggiungere il risultato desiderato. Creando agent dedicati con ruoli specializzati, si migliora efficienza e performance del compito.

### Impara in tempo reale

Framework avanzati offrono capacità di comprensione contestuale e adattamento in tempo reale.

**Come i team possono usarli**: i team possono implementare cicli di feedback dove gli agent apprendono dalle interazioni e adattano dinamicamente il loro comportamento, portando miglioramenti continui e affinamento delle capacità.

**Come funziona in pratica**: gli agent possono analizzare feedback utente, dati ambientali e risultati di compiti per aggiornare la loro base di conoscenza, modificare algoritmi decisionali e migliorare le prestazioni nel tempo. Questo processo iterativo di apprendimento consente agli agent di adattarsi a condizioni mutevoli e preferenze dell’utente, migliorando l’efficacia complessiva del sistema.

## Quali sono le differenze tra Microsoft Agent Framework e Microsoft Foundry Agent Service?

Ci sono molti modi per confrontare questi approcci, ma vediamo alcune differenze chiave in termini di design, capacità e casi d’uso target:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework offre un SDK snello per costruire agent AI usando `FoundryChatClient`. Permette agli sviluppatori di creare agent che sfruttano modelli Azure OpenAI con chiamate a strumenti integrate, gestione della conversazione e sicurezza aziendale tramite identità Azure.

**Casi d’uso**: costruzione di agent AI pronti per la produzione con uso di strumenti, flussi di lavoro multi-step e scenari di integrazione enterprise.

Ecco alcuni concetti chiave del Microsoft Agent Framework:

- **Agent**. Un agent viene creato tramite `FoundryChatClient` e configurato con un nome, istruzioni e strumenti. L’agent può:
  - **Processare messaggi utente** e generare risposte usando modelli Azure OpenAI.
  - **Chiamare strumenti** automaticamente in base al contesto della conversazione.
  - **Mantenere lo stato della conversazione** attraverso più interazioni.

  Ecco un frammento di codice che mostra come creare un agent:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Strumenti**. Il framework supporta la definizione di strumenti come funzioni Python che l’agent può invocare automaticamente. Gli strumenti sono registrati durante la creazione dell’agente:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Coordinamento multi-agente**. Puoi creare più agent con specializzazioni diverse e coordinare il loro lavoro:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Integrazione identità Azure**. Il framework usa `AzureCliCredential` (o `DefaultAzureCredential`) per un'autenticazione sicura senza chiavi, eliminando la necessità di gestire direttamente API key.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (precedentemente Azure AI Agent Service) è una piattaforma gestita per costruire, distribuire e scalare agent. Supporta agent prompt, agent basati su voce e agent ospitati, con modelli e strumenti supportati da Microsoft Foundry.

Foundry fornisce identità, scalabilità e osservabilità. La scelta del tipo di agent determina se Foundry gestisce l’orchestrazione o esegue il tuo codice agent.

Questo corso usa Microsoft Agent Framework con Foundry Agent Service V2. Distribuisci il codice del framework come agent ospitato quando vuoi hosting gestito da Foundry.

Lo stato preview dipende dalla capacità. Microsoft Copilot harness (preview) è un runtime opzionale, non lo stato dell’intero servizio.

Gli snippet SDK e i concetti di thread/run sotto illustrano la vecchia API Agent Service, non lo stack API V2 Responses del corso. Usa la [documentazione prompt-agent attuale](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) per quel modello. L’esempio precedente crea un agent con uno strumento definito dall’utente:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Concetti chiave

Microsoft Foundry Agent Service ha i seguenti concetti chiave:

- **Agent**. Microsoft Foundry Agent Service si integra con Microsoft Foundry. All’interno di Microsoft Foundry, un Agent AI agisce come un microservizio “smart” che può essere usato per rispondere a domande (RAG), eseguire azioni o automatizzare completamente flussi di lavoro. Ciò avviene combinando la potenza di modelli AI generativi con strumenti che gli permettono di accedere e interagire con fonti di dati reali. Ecco un esempio di un agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    In questo esempio, un agent viene creato con il modello `gpt-5-mini`, un nome `my-agent` e istruzioni `You are helpful agent`. L’agent è dotato di strumenti e risorse per eseguire compiti di interpretazione del codice.

- **Thread e messaggi**. Il thread è un altro concetto importante. Rappresenta una conversazione o interazione fra un agent e un utente. I thread possono essere usati per tracciare il progresso di una conversazione, memorizzare informazioni contestuali e gestire lo stato dell’interazione. Ecco un esempio di thread:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Nel codice precedente, viene creato un thread. Successivamente viene inviato un messaggio al thread. Chiamando `create_and_process_run`, viene chiesto all’agent di lavorare sul thread. Infine, i messaggi vengono recuperati e registrati per vedere la risposta dell’agent. I messaggi indicano il progresso della conversazione tra utente e agent. È importante anche capire che i messaggi possono essere di tipi diversi come testo, immagine o file, cioè che il lavoro degli agent ha prodotto per esempio un’immagine o una risposta testuale. Come sviluppatore, puoi usare queste informazioni per elaborare ulteriormente la risposta o presentarla all’utente.

- **Integrazione con Microsoft Agent Framework**. Microsoft Foundry Agent Service funziona perfettamente con Microsoft Agent Framework, il che significa che puoi costruire agent usando `FoundryChatClient` e distribuirli tramite Agent Service per scenari di produzione.

**Casi d’uso**: Microsoft Foundry Agent Service è progettato per applicazioni enterprise che richiedono deployment sicuro, scalabile e flessibile di agent AI.

## Qual è la differenza tra questi approcci?
 
Sembra che ci sia sovrapposizione, ma ci sono differenze chiave in termini di design, capacità e casi d’uso:
 
- **Microsoft Agent Framework (MAF)**: è un SDK pronto per la produzione per costruire agent AI. Offre un’API semplificata per creare agent con chiamate a strumenti, gestione della conversazione e integrazione con l’identità Azure.
- **Microsoft Foundry Agent Service**: è una piattaforma e servizio di deployment in Microsoft Foundry per agent. Offre connettività integrata a servizi come Azure OpenAI, Azure AI Search, Bing Search ed esecuzione di codice.
 
Ancora indeciso su quale scegliere?

### Casi d’uso
 
Vediamo se possiamo aiutarti passando in rassegna alcuni casi d’uso comuni:
 
> D: Sto costruendo applicazioni di agent AI per la produzione e voglio iniziare velocemente
>

>R: Microsoft Agent Framework è un’ottima scelta. Fornisce un’API semplice e pythonica tramite `FoundryChatClient` che ti permette di definire agent con strumenti e istruzioni in poche righe di codice.

>D: Ho bisogno di deployment enterprise con integrazioni Azure come Search ed esecuzione di codice
>
> R: Microsoft Foundry Agent Service è la soluzione migliore. È un servizio platform che offre capacità integrate per modelli multipli, Azure AI Search, Bing Search e Azure Functions. Facilita la costruzione dei tuoi agent nel Portale Foundry e il deployment su scala.
 
> D: Sono ancora confuso, dammi solo un’opzione
>
> R: Inizia con Microsoft Agent Framework per costruire i tuoi agent, e poi usa Microsoft Foundry Agent Service quando devi distribuirli e scalarli in produzione. Questo approccio ti permette di iterare rapidamente sulla logica dell’agente pur avendo una strada chiara verso il deployment enterprise.
 
Riassumiamo le differenze chiave in una tabella:

| Framework | Focus | Concetti Chiave | Casi d’Uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK per agent semplificato con chiamata a strumenti | Agenti, Strumenti, Identità Azure | Costruzione di agenti AI, uso degli strumenti, workflow multi-step |
| Microsoft Foundry Agent Service | Modelli flessibili, sicurezza enterprise, generazione di codice, chiamata a strumenti | Modularità, Collaborazione, Orchestrazione dei processi | Distribuzione sicura, scalabile e flessibile di agenti AI |

## Tipi di agenti Microsoft a colpo d'occhio

Microsoft classifica gli agenti in base alla piattaforma, quindi la stessa parola può descrivere scelte diverse. Parti da una domanda: **chi gestisce l'orchestrazione e il runtime – Microsoft o tu?** Orchestrazione significa decidere cosa succede dopo: chiamare un modello, usare uno strumento o delegare il lavoro. Il runtime è l'ambiente che esegue questi passaggi.

Tieni questa domanda separata dai tipi di agenti basati sul comportamento nella Lezione 01. Un assistente di viaggio basato su obiettivi potrebbe usare diverse piattaforme Microsoft. Qui stai scegliendo come costruirlo e farlo funzionare, non cambiando il suo obiettivo. Prima decidi quanto dell'esecuzione dell'agente devi gestire, poi confronti le opzioni di piattaforma.

### Microsoft 365 Copilot

Se i tuoi utenti lavorano in Microsoft 365 Copilot, scegli tra estendere il motore di Copilot o connettere un agente con un proprio motore. Entrambi gli approcci possono collocare un agente dove le persone lavorano; la differenza importante è chi controlla i suoi modelli e l'orchestrazione.

| Tipo | Cos’è | Chi lo gestisce | Costruito con |
| --- | --- | --- | --- |
| Agente dichiarativo | Aggiunge le tue istruzioni, conoscenze e azioni all'orchestratore e ai modelli di Copilot. Eredita sicurezza, conformità e requisiti di Responsible AI di Microsoft 365. | Microsoft gestisce il motore in Microsoft 365. Nessuna hosting aggiuntiva dell'agente. | Agent Builder o Copilot Studio; Work IQ Dev Tools è la raccomandazione attuale per scenari pro-code supportati. |
| Agente con motore personalizzato | Permette di scegliere modelli, orchestrazione, conoscenze e competenze per scenari complessi, autonomi o agent-to-agent. | Il motore scelto gira fuori dall'orchestrazione integrata di Copilot. Soluzioni personalizzate richiedono hosting esterno a Microsoft 365; Copilot Studio offre un’opzione gestita. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Non scegliere solo in base all’app dove appare l’agente. Un’esperienza in Teams o Outlook non significa automaticamente un agente dichiarativo. Se ti servono modelli e orchestrazione propri dietro quell’esperienza, considera invece un agente con motore personalizzato. Con un motore personalizzato, sei anche responsabile di garantire che la soluzione rispetti requisiti di sicurezza, conformità e Responsible AI.

### Microsoft Foundry Agent Service

In Azure, Foundry Agent Service offre una scelta simile tra configurazione e codice. Scegli un agente prompt quando istruzioni, modello e strumenti descrivono ciò che ti serve. Scegli un agente hosted quando la tua applicazione deve fornire il framework e l’orchestrazione.

| Tipo | Cos’è | Chi lo gestisce | Sceglilo quando |
| --- | --- | --- | --- |
| Agente prompt | Configurazione versionata di modello, istruzioni e strumenti, invocata tramite l’API Responses. | Foundry gestisce orchestrazione e runtime. | Vuoi il percorso più veloce senza distribuire codice di orchestrazione. |
| Agente prompt vocale | Un agente vocale in tempo reale connesso tramite Voice Live. | Foundry gestisce orchestrazione vocale. | Hai bisogno di interazioni parlate senza gestire l’orchestrazione vocale. |
| Agente hosted | Il tuo codice e framework, come Microsoft Agent Framework o LangGraph, in un container. | Gestisci la logica agente; Foundry fornisce endpoint, identità, scalabilità e osservabilità. | Hai bisogno di un framework, stato, middleware o orchestrazione multi-agente tuoi. Questo è il percorso di distribuzione per il codice Agent Framework del corso. |

Chiamare Foundry non richiede un agente salvato. Chiama direttamente l’API Responses se la tua applicazione fornisce modello, istruzioni e strumenti a ogni richiesta. Mantieni distinta questa opzione da un agente prompt salvato: la definizione dell’agente vive nella tua applicazione, non in una risorsa agent Foundry versionata.

> [!NOTE]
> I workflow dichiarativi Foundry (anteprima) sono stati ritirati il 1 dicembre 2026. Usa l’orchestrazione basata su codice con Microsoft Agent Framework invece. Questo ritiro non impatta l’orchestrazione basata su codice negli agenti hosted. Vedi le [linee guida per la migrazione dei workflow](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — un runtime, non un nuovo tipo di agente

Un harness è il motore intorno al modello che gestisce il ciclo agente. Il **Microsoft Copilot harness (anteprima)** decide il passo successivo a runtime, chiama strumenti, applica competenze, lavora con file in un sandbox e delega compiti a subagent. Microsoft gestisce ciclo e sandbox; tu fornisci conoscenze, competenze e strumenti.

**In Foundry (anteprima pubblica)**, annunciato il 28 ottobre 2026, l’harness è un runtime opzionale per agenti prompt. La tua risorsa resta un agente prompt e lo invochi ancora tramite API Responses. Selezionare questo runtime non trasforma il tuo agente in un agente hosted.

Aggiunge strumenti integrati di file-system, shell, web-fetch e subagent, insieme a strumenti MCP supportati e competenze riutilizzabili confezionate come cartelle con `SKILL.md`. Ogni conversazione ha un workspace sandbox separato. Collega questa idea a [context engineering nella Lezione 12](../12-context-engineering/README.md): le competenze danno all’agente procedure riutilizzabili e contesto di supporto per il suo lavoro.

**In Copilot Studio (anteprima)**, l’harness è un’alternativa a quello standard. Descrivi l’agente in linguaggio naturale invece di scrivere esplicitamente argomenti di conversazione. Le competenze sostituiscono gli strumenti prompt, i hook sostituiscono gli argomenti e il code interpreter è integrato. La memoria (anteprima) aggiunge contesto da interazioni precedenti; consulta [Lezione 13](../13-agent-memory/README.md) per i concetti di memoria sottostanti. Costruire, testare, valutare e usare questi agenti può consumare Crediti Copilot attraverso fatturazione basata sull’uso.

Controlla i limiti di anteprima prima di sceglierlo. In Foundry, seleziona l’harness solo quando crei l’agente; non puoi passare da un agente esistente e non è supportato il bring-your-own-model. In Copilot Studio, scegli anche alla creazione, ma la documentazione attuale supporta creare un agente con harness da un agente con harness standard; il trasferimento indietro non è supportato. Non dare per scontato che le due piattaforme abbiano opzioni di migrazione identiche. Microsoft non raccomanda l’anteprima harness Foundry per carichi di lavoro in produzione.

### Quale scegliere?

> D: Il mio agente vive in Teams o Outlook e voglio che Microsoft gestisca tutto.
>
> R: Scegli un agente dichiarativo usando il motore di Microsoft 365 Copilot.

> D: Voglio l’agente più governato e veloce in Azure.
>
> R: Parti da un agente prompt Foundry.

> D: Il mio agente prompt ha bisogno di lavoro multi-step con file, strumenti e competenze, e l’anteprima va bene.
>
> R: Considera un agente prompt con Microsoft Copilot harness (anteprima).

> D: Ho bisogno di un mio framework, stato, middleware o orchestrazione multi-agente.
>
> R: Scegli un agente hosted Foundry.

> D: Ho bisogno di modelli e orchestrazione mie, ma gli utenti incontrano l’agente in Microsoft 365 Copilot.
>
> R: Scegli un agente con motore personalizzato.

Regola empirica: **Vuoi che Microsoft gestisca il cervello? Agente dichiarativo o prompt. Devi possedere il cervello? Motore personalizzato o agente hosted.** Qui, "cervello" significa orchestrazione, non solo selezione modello.

### Verifica delle conoscenze

**1. Il Microsoft Copilot harness è un nuovo tipo di agente?**

<details>
<summary>Risposta</summary>

No. È una scelta di runtime; un agente prompt Foundry rimane un agente prompt.
</details>

**2. Quale tipo di agente Foundry distribuisce codice Microsoft Agent Framework?**

<details>
<summary>Risposta</summary>

Un agente hosted.
</details>

**3. Quale tipo di agente Microsoft 365 usa l’orchestratore di Copilot stesso?**

<details>
<summary>Risposta</summary>

Un agente dichiarativo.
</details>

## Posso integrare direttamente i miei strumenti esistenti dell’ecosistema Azure o servono soluzioni autonome?

La risposta è sì, puoi integrare direttamente i tuoi strumenti esistenti dell’ecosistema Azure soprattutto con Microsoft Foundry Agent Service, poiché è stato costruito per funzionare senza problemi con altri servizi Azure. Potresti per esempio integrare Bing, Azure AI Search e Azure Functions. C’è anche un’integrazione profonda con Microsoft Foundry.

Microsoft Agent Framework integra anche i servizi Azure tramite `FoundryChatClient` e identità Azure, permettendoti di chiamare direttamente i servizi Azure dagli strumenti del tuo agente.

## Codici di esempio

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Hai altre domande sugli AI Agent Framework?

Unisciti al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare a ore d'ufficio e risolvere i tuoi dubbi sugli AI Agents.

## Riferimenti

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Panoramica Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Confronto tra agenti dichiarativi e con motore personalizzato in Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Panoramica Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti prompt in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usare il Microsoft Copilot harness con agenti prompt (anteprima)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annuncio Microsoft Copilot harness in Foundry (28 ottobre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness in Copilot Studio (anteprima)</a>

## Lezione precedente

[Introduzione agli AI Agents e ai casi d’uso](../01-intro-to-ai-agents/README.md)

## Lezione successiva

[Comprendere i pattern di design agentico](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->