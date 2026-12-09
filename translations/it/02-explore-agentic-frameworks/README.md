[![Esplorare i framework per agenti IA](../../../translated_images/it/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_

# Esplorare i framework per agenti IA

I framework per agenti IA sono piattaforme software progettate per semplificare la creazione, la distribuzione e la gestione degli agenti IA. Questi framework forniscono agli sviluppatori componenti predefiniti, astrazioni e strumenti che semplificano lo sviluppo di sistemi IA complessi.

Questi framework aiutano gli sviluppatori a concentrarsi sugli aspetti specifici delle proprie applicazioni, fornendo approcci standardizzati alle sfide comuni nello sviluppo di agenti IA. Migliorano la scalabilità, l'accessibilità e l'efficienza nella creazione di sistemi IA.

## Introduzione 

Questa lezione tratterà:

- Cosa sono i framework per agenti IA e quali risultati permettono agli sviluppatori di ottenere?
- In che modo i team possono usarli per creare rapidamente prototipi, iterare e migliorare le capacità dei propri agenti?
- Quali sono le differenze tra i framework e gli strumenti creati da Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrare direttamente gli strumenti del mio ecosistema Azure esistente o ho bisogno di soluzioni autonome?
- Che cos'è Microsoft Foundry Agent Service e in che modo mi è utile?
- Quali tipi di agenti Microsoft soddisfano le tue esigenze e in che modo l'harness Microsoft Copilot (anteprima) modifica il runtime?

## Obiettivi di apprendimento

Gli obiettivi di questa lezione sono aiutarti a comprendere:

- Il ruolo dei framework per agenti IA nello sviluppo dell'IA.
- Come sfruttare i framework per agenti IA per creare agenti intelligenti.
- Le funzionalità principali abilitate dai framework per agenti IA.
- Le differenze tra Microsoft Agent Framework e Microsoft Foundry Agent Service.
- Come scegliere i tipi di agenti Microsoft in base a chi gestisce l'orchestrazione e il runtime e distinguere un tipo di agente dall'harness Microsoft Copilot (anteprima).

## Cosa sono i framework per agenti IA e cosa permettono agli sviluppatori di fare?

I framework IA tradizionali possono aiutarti a integrare l'IA nelle tue app e a migliorarle nei seguenti modi:

- **Personalizzazione**: l'IA può analizzare il comportamento e le preferenze degli utenti per fornire consigli, contenuti ed esperienze personalizzati.
Esempio: i servizi di streaming come Netflix usano l'IA per suggerire film e programmi in base alla cronologia di visualizzazione, migliorando il coinvolgimento e la soddisfazione degli utenti.
- **Automazione ed efficienza**: l'IA può automatizzare attività ripetitive, semplificare i flussi di lavoro e migliorare l'efficienza operativa.
Esempio: le app di assistenza clienti usano chatbot basati sull'IA per gestire le richieste più comuni, riducendo i tempi di risposta e lasciando agli operatori umani più tempo per le questioni complesse.
- **Esperienza utente migliorata**: l'IA può migliorare l'esperienza utente complessiva offrendo funzionalità intelligenti come il riconoscimento vocale, l'elaborazione del linguaggio naturale e il testo predittivo.
Esempio: gli assistenti virtuali come Siri e Google Assistant usano l'IA per comprendere e rispondere ai comandi vocali, semplificando l'interazione degli utenti con i propri dispositivi.

### Sembra tutto fantastico, vero? Perché allora abbiamo bisogno del framework per agenti IA?

I framework per agenti IA sono qualcosa di più dei semplici framework IA. Sono progettati per consentire la creazione di agenti intelligenti in grado di interagire con gli utenti, altri agenti e l'ambiente per raggiungere obiettivi specifici. Questi agenti possono mostrare un comportamento autonomo, prendere decisioni e adattarsi alle condizioni mutevoli. Vediamo alcune delle funzionalità principali abilitate dai framework per agenti IA:

- **Collaborazione e coordinamento tra agenti**: consentono di creare più agenti IA in grado di lavorare insieme, comunicare e coordinarsi per risolvere attività complesse.
- **Automazione e gestione delle attività**: forniscono meccanismi per automatizzare flussi di lavoro composti da più passaggi, delegare attività e gestire dinamicamente le attività tra gli agenti.
- **Comprensione del contesto e adattamento**: dotano gli agenti della capacità di comprendere il contesto, adattarsi ai cambiamenti dell'ambiente e prendere decisioni basate su informazioni in tempo reale.

In sintesi, gli agenti ti permettono di fare di più, portare l'automazione a un livello superiore e creare sistemi più intelligenti, in grado di adattarsi e imparare dall'ambiente circostante.

## Come creare rapidamente prototipi, iterare e migliorare le capacità dell'agente?

È un panorama in rapida evoluzione, ma ci sono alcuni elementi comuni alla maggior parte dei framework per agenti IA che possono aiutarti a creare rapidamente prototipi e iterare: componenti modulari, strumenti collaborativi e apprendimento in tempo reale. Esaminiamoli:

- **Usare componenti modulari**: gli SDK IA offrono componenti predefiniti come connettori IA e di memoria, chiamate di funzioni tramite linguaggio naturale o plug-in di codice, modelli di prompt e altro ancora.
- **Sfruttare gli strumenti collaborativi**: progettare agenti con ruoli e attività specifici, consentendo loro di testare e perfezionare flussi di lavoro collaborativi.
- **Apprendere in tempo reale**: implementare cicli di feedback in cui gli agenti imparano dalle interazioni e modificano dinamicamente il proprio comportamento.

### Usare componenti modulari

SDK come Microsoft Agent Framework offrono componenti predefiniti quali connettori IA, definizioni di strumenti e gestione degli agenti.

**Come possono usarli i team**: i team possono assemblare rapidamente questi componenti per creare un prototipo funzionante senza partire da zero, consentendo di sperimentare e iterare rapidamente.

**Come funziona nella pratica**: puoi usare un parser predefinito per estrarre informazioni dall'input dell'utente, un modulo di memoria per archiviare e recuperare dati e un generatore di prompt per interagire con gli utenti, senza dover creare questi componenti da zero.

**Codice di esempio**. Vediamo un esempio di come usare Microsoft Agent Framework con `FoundryChatClient` per fare in modo che il modello risponda all'input dell'utente richiamando uno strumento:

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

Questo esempio mostra come sfruttare un parser predefinito per estrarre informazioni chiave dall'input dell'utente, come l'origine, la destinazione e la data di una richiesta di prenotazione di un volo. Questo approccio modulare ti consente di concentrarti sulla logica di alto livello.

### Sfruttare gli strumenti collaborativi

Framework come Microsoft Agent Framework facilitano la creazione di più agenti che possono lavorare insieme.

**Come possono usarli i team**: i team possono progettare agenti con ruoli e attività specifici, consentendo loro di testare e perfezionare flussi di lavoro collaborativi e migliorare l'efficienza complessiva del sistema.

**Come funziona nella pratica**: puoi creare un team di agenti in cui ciascun agente ha una funzione specializzata, come il recupero dei dati, l'analisi o il processo decisionale. Questi agenti possono comunicare e condividere informazioni per raggiungere un obiettivo comune, come rispondere a una richiesta dell'utente o completare un'attività.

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

Il codice precedente mostra come creare un'attività che coinvolge più agenti che lavorano insieme per analizzare i dati. Ogni agente svolge una funzione specifica e l'attività viene eseguita coordinando gli agenti per raggiungere il risultato desiderato. Creando agenti dedicati con ruoli specializzati, puoi migliorare l'efficienza e le prestazioni delle attività.

### Apprendere in tempo reale

I framework avanzati offrono funzionalità per comprendere il contesto e adattarsi in tempo reale.

**Come possono usarle i team**: i team possono implementare cicli di feedback in cui gli agenti imparano dalle interazioni e modificano dinamicamente il proprio comportamento, migliorando e perfezionando continuamente le proprie capacità.

**Come funziona nella pratica**: gli agenti possono analizzare il feedback degli utenti, i dati ambientali e i risultati delle attività per aggiornare la propria base di conoscenze, modificare gli algoritmi decisionali e migliorare le prestazioni nel tempo. Questo processo di apprendimento iterativo consente agli agenti di adattarsi ai cambiamenti delle condizioni e delle preferenze degli utenti, migliorando l'efficacia complessiva del sistema.

## Quali sono le differenze tra Microsoft Agent Framework e Microsoft Foundry Agent Service?

Esistono molti modi per confrontare questi approcci, ma vediamo alcune differenze chiave in termini di progettazione, funzionalità e casi d'uso previsti:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework fornisce SDK per creare agenti e flussi di lavoro multi-agente. `FoundryChatClient` connette l'applicazione a una distribuzione del modello in un progetto Foundry; non crea né pubblica un agente gestito da Foundry. Il codice e gli strumenti vengono eseguiti nel processo chiamante e l'identità Azure fornisce l'accesso senza chiavi.

**Casi d'uso**: creazione di agenti IA pronti per la produzione, con utilizzo di strumenti, flussi di lavoro in più passaggi e scenari di integrazione aziendale.

Ecco alcuni concetti fondamentali importanti di Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` è il client del modello. Chiamando `provider.as_agent()` si crea un agente Agent Framework nell'applicazione, configurato con un nome, istruzioni e strumenti. L'agente può:
  - **Elaborare i messaggi degli utenti** e generare risposte usando una distribuzione del modello nel progetto Foundry.
  - **Richiamare strumenti** automaticamente in base al contesto della conversazione.
  - **Continuare una conversazione** quando l'applicazione riutilizza lo stesso thread.

  Ecco un frammento di codice che mostra come creare un agente:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Strumenti**. Il framework supporta la definizione di strumenti come funzioni Python che l'agente può richiamare automaticamente. Gli strumenti vengono registrati durante la creazione dell'agente:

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

- **Coordinamento multi-agente**. Puoi creare più agenti con specializzazioni diverse e coordinarne il lavoro:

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

- **Integrazione con Azure Identity**. Il framework usa `AzureCliCredential` (o `DefaultAzureCredential`) per un'autenticazione sicura e senza chiavi, eliminando la necessità di gestire direttamente le chiavi API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (in precedenza Azure AI Agent Service) è una piattaforma gestita per creare, distribuire e scalare agenti. Supporta agenti basati su prompt, agenti basati su prompt con voce e agenti ospitati, con modelli e strumenti supportati da Microsoft Foundry.

Foundry fornisce identità, scalabilità e osservabilità. Il tipo di agente scelto determina se Foundry gestisce l'orchestrazione o esegue il codice del tuo agente.

Il notebook Python principale esegue l'agente nel kernel e invia richieste all'API Responses del progetto. Per eseguire invece l'agente in Foundry, crea un agente basato su prompt gestito oppure distribuisci il codice del tuo framework come agente ospitato.

### Creare un agente basato su prompt gestito

A differenza di `provider.as_agent()`, `project.agents.create_version()` salva una definizione con versione nel progetto. Questo esempio usa la configurazione di [Configurazione del corso](../00-course-setup/README.md). Pone due domande a un assistente del menu nella stessa conversazione, poi elimina la conversazione e la versione creata.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Creare un agente basato su prompt con l'harness Microsoft Copilot (anteprima)

L'harness è un runtime facoltativo per un **nuovo agente basato su prompt**, non un altro tipo di agente. Esegui l'[esempio di creazione e invocazione dell'harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) dalla directory principale del repository dopo aver completato la [Configurazione del corso](../00-course-setup/README.md). Usa l'endpoint del progetto e la distribuzione del modello in `.env`, crea un agente basato su prompt con un nome univoco, lo invoca tramite un client Responses associato all'agente, quindi elimina la conversazione e l'agente.

L'esempio chiede all'harness di creare e leggere un itinerario immaginario nel suo spazio di lavoro isolato. Gli strumenti dello spazio di lavoro integrati sono abilitati per impostazione predefinita, ma la disponibilità di modelli e strumenti dipende dall'area del progetto e dai criteri del servizio. Il progetto richiede il ruolo **Foundry User** e il modello deve supportare il ragionamento e la chiamata degli strumenti in un'area che supporta l'harness. Le funzionalità di anteprima possono cambiare e Microsoft non consiglia l'harness Foundry in anteprima per la produzione. L'harness richiede una conversazione esplicita e l'endpoint associato all'agente; non sostituirlo con l'endpoint Responses a livello di progetto o con `previous_response_id`.

### Distribuire un agente ospitato

Un agente ospitato esegue il codice del tuo framework in Foundry. A differenza dell'esempio dell'agente basato su prompt precedente, questo percorso pacchettizza e distribuisce il codice dell'applicazione e richiede il ruolo **Foundry Project Manager**, un progetto/modello compatibile e i prerequisiti per gli agenti ospitati, come Application Insights. Segui la [guida introduttiva agli agenti ospitati](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e il relativo [esempio Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) per un flusso di lavoro aggiornato completo, dalla creazione alla distribuzione e all'invocazione, fino alla pulizia.

L'[host LangGraph Responses della lezione 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) mostra come il codice di un framework possa servire localmente il protocollo Responses; da solo, non è una distribuzione Foundry. Consulta la [lezione 16](../16-deploying-scalable-agents/README.md) per i modelli di distribuzione in produzione.

### Concetti fondamentali

- **Versione dell'agente**: il modello, le istruzioni e gli strumenti archiviati in Foundry. Fare riferimento all'agente per nome consente al servizio di usare quella definizione a ogni turno.
- **Conversazione**: la cronologia lato servizio condivisa da entrambe le chiamate. Riutilizzarne l'ID consente all'assistente del menu di capire a cosa si riferisce «lo».
- **Risposta**: il risultato di un turno, che può includere testo e chiamate agli strumenti. Leggi `output_text` per ottenere una risposta testuale.

Consulta la [guida introduttiva agli agenti basati su prompt di Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) per informazioni sul ciclo di vita del servizio e per esempi in altre lingue.

**Casi d'uso**: Microsoft Foundry Agent Service è progettato per applicazioni aziendali che richiedono una distribuzione sicura, scalabile e flessibile degli agenti IA.

## Qual è la differenza tra questi approcci?
 
È vero che sembrano sovrapporsi, ma presentano differenze chiave in termini di progettazione, funzionalità e casi d'uso previsti:
 
- **Microsoft Agent Framework (MAF)**: è un SDK pronto per la produzione per creare agenti IA. Offre un'API semplificata per creare agenti con chiamate agli strumenti, gestione delle conversazioni e integrazione con Azure Identity.
- **Microsoft Foundry Agent Service**: è una piattaforma e un servizio di distribuzione per agenti in Microsoft Foundry. Offre connettività integrata a servizi come Azure OpenAI, Azure AI Search, Bing Search e l'esecuzione di codice.
 
Non sai ancora quale scegliere?

### Casi d'uso
 
Vediamo se riusciamo ad aiutarti esaminando alcuni casi d'uso comuni:
 
> D: Sto sviluppando applicazioni di agenti IA per la produzione e voglio iniziare rapidamente
>

>R: Microsoft Agent Framework è un'ottima scelta. Offre un'API semplice e idiomatica per Python tramite `FoundryChatClient` che consente di definire agenti con strumenti e istruzioni usando poche righe di codice.

>D: Ho bisogno di una distribuzione di livello aziendale con integrazioni Azure come Search ed esecuzione di codice
>
> R: Microsoft Foundry Agent Service è la soluzione più adatta. È un servizio di piattaforma che offre funzionalità integrate per più modelli, Azure AI Search, Bing Search e Azure Functions. Semplifica la creazione degli agenti nel Foundry Portal e la loro distribuzione su larga scala.
 
> D: Sono ancora confuso, dammi solo un'opzione
>
> R: Inizia con Microsoft Agent Framework per creare i tuoi agenti, quindi usa Microsoft Foundry Agent Service quando devi distribuirli e scalarli in produzione. Questo approccio ti consente di iterare rapidamente sulla logica degli agenti, mantenendo un percorso chiaro verso la distribuzione aziendale.
 
Riassumiamo le differenze principali in una tabella:

| Framework | Ambito | Concetti fondamentali | Casi d'uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK per agenti semplificato con chiamate agli strumenti | Agenti, strumenti, Azure Identity | Creazione di agenti IA, uso degli strumenti, flussi di lavoro in più passaggi |
| Microsoft Foundry Agent Service | Modelli flessibili, sicurezza aziendale, generazione di codice, chiamate agli strumenti | Modularità, collaborazione, orchestrazione dei processi | Distribuzione di agenti IA sicura, scalabile e flessibile |

## Tipi di agenti Microsoft a colpo d'occhio

Microsoft classifica gli agenti in base alla piattaforma, quindi la stessa parola può descrivere opzioni diverse. Parti da una domanda: **chi gestisce l'orchestrazione e il runtime: Microsoft o tu?** L'orchestrazione consiste nel decidere cosa succede dopo: chiamare un modello, usare uno strumento o delegare il lavoro. Il runtime è l'ambiente che esegue questi passaggi.

Tieni distinta questa domanda dai tipi di agenti basati sul comportamento trattati nella Lezione 01. Un assistente di viaggio basato su obiettivi potrebbe usare diverse piattaforme Microsoft. Qui scegli come creare ed eseguire l'agente, non ne cambi l'obiettivo. Per prima cosa, decidi quanto dell'esecuzione dell'agente devi gestire tu, poi confronta le opzioni della piattaforma.

### Microsoft 365 Copilot

Se i tuoi utenti lavorano in Microsoft 365 Copilot, scegli tra estendere il motore di Copilot e collegare un agente dotato di un proprio motore. Entrambi gli approcci possono offrire un agente nell'ambiente di lavoro degli utenti; la differenza importante è chi controlla i modelli e l'orchestrazione.

| Tipo | Cos'è | Chi lo esegue | Strumenti di sviluppo |
| --- | --- | --- | --- |
| Agente dichiarativo | Aggiunge le tue istruzioni, conoscenze e azioni all'orchestratore e ai modelli di Copilot. Eredita i requisiti di sicurezza, conformità e IA responsabile di Microsoft 365. | Microsoft esegue il motore in Microsoft 365. Non serve un hosting aggiuntivo per l'agente. | Agent Builder o Copilot Studio; Work IQ Dev Tools è la raccomandazione attuale per gli scenari supportati di sviluppo professionale con codice. |
| Agente con motore personalizzato | Ti consente di scegliere modelli, orchestrazione, conoscenze e competenze per scenari complessi, autonomi o da agente ad agente. | Il motore scelto viene eseguito al di fuori dell'orchestrazione integrata di Copilot. Le soluzioni personalizzate richiedono hosting al di fuori di Microsoft 365; Copilot Studio offre un'opzione gestita. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Non scegliere basandoti solo sull'app in cui appare l'agente. Un'esperienza in Teams o Outlook non implica automaticamente che si tratti di un agente dichiarativo. Se per quell'esperienza ti servono modelli e orchestrazione personalizzati, valuta invece un agente con motore personalizzato. Con un motore personalizzato, sei anche responsabile di garantire che la soluzione soddisfi i requisiti di sicurezza, conformità e IA responsabile.

### Microsoft Foundry Agent Service

In Azure, Foundry Agent Service offre una scelta simile tra configurazione e codice. Scegli un agente basato su prompt quando le istruzioni, un modello e gli strumenti descrivono ciò di cui hai bisogno. Scegli un agente ospitato quando l'applicazione deve fornire il framework e l'orchestrazione.

| Tipo | Cos'è | Chi lo esegue | Sceglilo quando |
| --- | --- | --- | --- |
| Agente basato su prompt | Una configurazione versionata di modello, istruzioni e strumenti, richiamata tramite Responses API. | Foundry gestisce l'orchestrazione e il runtime. | Vuoi il percorso più rapido senza distribuire codice di orchestrazione. |
| Agente basato su prompt con harness Microsoft Copilot (anteprima) | Lo stesso tipo di agente basato su prompt, con un runtime harness gestito facoltativo. | Foundry esegue l'harness e il relativo spazio di lavoro isolato. | Ti servono operazioni supportate in più passaggi con file, strumenti o competenze e accetti le limitazioni dell'anteprima. |
| Agente vocale basato su prompt | Un agente vocale in tempo reale connesso tramite Voice Live. | Foundry gestisce l'orchestrazione vocale. | Ti servono interazioni vocali senza ospitare l'orchestrazione vocale. |
| Agente ospitato | Il tuo codice e il tuo framework, come Microsoft Agent Framework o LangGraph, eseguiti in un contenitore. | Gestisci la logica dell'agente; Foundry fornisce l'endpoint, l'identità, la scalabilità e l'osservabilità. | Ti servono un framework, uno stato, un middleware o un'orchestrazione multi-agente personalizzati. Questo è il percorso di distribuzione per il codice di Agent Framework del corso. |

Non è necessario salvare un agente per chiamare Foundry. Chiama direttamente Responses API se l'applicazione fornisce il modello, le istruzioni e gli strumenti a ogni richiesta. Distingui questa opzione da un agente basato su prompt salvato: la definizione dell'agente risiede nell'applicazione, anziché in una risorsa agente di Foundry con versione.

> [!NOTE]
> I flussi di lavoro dichiarativi di Foundry (anteprima) sono stati ritirati il 1° dicembre 2026. Usa invece l'orchestrazione basata su codice con Microsoft Agent Framework. Questo ritiro non riguarda l'orchestrazione basata su codice negli agenti ospitati. Consulta le [indicazioni per la migrazione dei flussi di lavoro](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harness Microsoft Copilot: un runtime, non un nuovo tipo di agente

Un harness è il motore che circonda il modello e gestisce il ciclo dell'agente. **L'harness Microsoft Copilot (anteprima)** decide in fase di esecuzione il passaggio successivo, chiama gli strumenti, applica le competenze, lavora con i file in una sandbox e delega le attività ai sottoagenti. Microsoft gestisce il ciclo e la sandbox; tu fornisci le conoscenze, le competenze e gli strumenti.

**In Foundry (anteprima pubblica)**, annunciato il 28 ottobre 2026, l'harness è un runtime facoltativo per gli agenti basati su prompt. La risorsa rimane un agente basato su prompt e continui a richiamarla tramite Responses API. La selezione di questo runtime non trasforma l'agente in un agente ospitato.

Aggiunge strumenti integrati per il file system, la shell, il recupero di contenuti dal Web e i sottoagenti, oltre agli strumenti MCP supportati e alle competenze riutilizzabili, distribuite come cartelle con `SKILL.md`. Ogni conversazione riceve uno spazio di lavoro distinto e isolato in una sandbox. Collega questo concetto alla [progettazione del contesto nella Lezione 12](../12-context-engineering/README.md): le competenze forniscono all'agente procedure riutilizzabili e il contesto di supporto per il suo lavoro.

**In Copilot Studio (anteprima)**, l'harness è un'alternativa all'harness standard. Descrivi l'agente in linguaggio naturale invece di creare argomenti di conversazione espliciti. Le competenze sostituiscono gli strumenti dei prompt, gli hook sostituiscono gli argomenti e l'interprete di codice è integrato. La memoria (anteprima) aggiunge il contesto delle interazioni precedenti; consulta la [Lezione 13](../13-agent-memory/README.md) per i concetti fondamentali relativi alla memoria. La creazione, il test, la valutazione e l'uso di questi agenti possono consumare Copilot Credits tramite la fatturazione in base all'utilizzo.

Verifica i limiti dell'anteprima prima di scegliere questa opzione. In Foundry, seleziona l'harness solo quando crei l'agente; non puoi passare a questo harness con un agente esistente e non è supportato l'uso di modelli propri. In Copilot Studio, la scelta avviene anch'essa in fase di creazione, ma la documentazione attuale supporta la creazione di un agente basato sull'harness a partire da un agente con harness standard; non è supportato il passaggio inverso. Non dare per scontato che le due piattaforme offrano le stesse opzioni di migrazione. Microsoft sconsiglia l'anteprima dell'harness di Foundry per i carichi di lavoro di produzione.

### Quale dovrei scegliere?

> D: Il mio agente è in Teams o Outlook e voglio che Microsoft gestisca tutto.
>
> R: Scegli un agente dichiarativo che usa il motore di Microsoft 365 Copilot.

> D: Voglio l'agente regolamentato più rapido da realizzare in Azure.
>
> R: Inizia con un agente basato su prompt di Foundry.

> D: Il mio agente basato su prompt ha bisogno di operazioni in più passaggi con file, strumenti e competenze, e l'anteprima va bene.
>
> R: Valuta un agente basato su prompt con l'harness Microsoft Copilot (anteprima).

> D: Mi servono un framework, uno stato, un middleware o un'orchestrazione multi-agente personalizzati.
>
> R: Scegli un agente ospitato di Foundry.

> D: Mi servono modelli e orchestrazione personalizzati, ma gli utenti interagiscono con l'agente in Microsoft 365 Copilot.
>
> R: Scegli un agente con motore personalizzato.

Regola pratica: **Vuoi che Microsoft gestisca il cervello? Agente dichiarativo o basato su prompt. Devi gestire tu il cervello? Agente con motore personalizzato o ospitato.** Qui, per "cervello" si intende l'orchestrazione, non solo la selezione del modello.

### Verifica delle conoscenze

**1. L'harness Microsoft Copilot è un nuovo tipo di agente?**

<details>
<summary>Risposta</summary>

No. È una scelta di runtime; un agente basato su prompt di Foundry resta un agente basato su prompt.
</details>

**2. Quale tipo di agente di Foundry distribuisce codice di Microsoft Agent Framework?**

<details>
<summary>Risposta</summary>

Un agente ospitato.
</details>

**3. Quale tipo di agente di Microsoft 365 usa l'orchestratore di Copilot?**

<details>
<summary>Risposta</summary>

Un agente dichiarativo.
</details>

## Posso integrare direttamente gli strumenti del mio ecosistema Azure esistente o mi servono soluzioni autonome?

La risposta è sì: puoi integrare direttamente gli strumenti del tuo ecosistema Azure esistente, soprattutto con Microsoft Foundry Agent Service, che è stato progettato per funzionare perfettamente con altri servizi Azure. Potresti, per esempio, integrare Bing, Azure AI Search e Azure Functions. È inoltre disponibile una profonda integrazione con Microsoft Foundry.

Microsoft Agent Framework si integra anche con i servizi Azure tramite `FoundryChatClient` e Azure identity, consentendoti di chiamare i servizi Azure direttamente dagli strumenti dell'agente.

## Codice di esempio

Per il notebook di Foundry, completa la [configurazione del corso e le verifiche di accesso](../00-course-setup/README.md#verify-your-setup). Il notebook separato di Azure OpenAI chiama direttamente un modello; un'esecuzione completata correttamente non verifica l'accesso al tuo progetto Foundry.

- Esercizio nel portale: [Crea un agente in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Crea e richiama un agente basato su prompt di Foundry con l'harness Copilot (anteprima)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Distribuisci un agente ospitato di Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Hai altre domande sui framework per agenti IA?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Riferimenti

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Panoramica di Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Confronto tra agenti dichiarativi di Microsoft 365 Copilot e agenti con motore personalizzato</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Panoramica di Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti basati su prompt in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Distribuisci un agente ospitato</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Esempio di agente ospitato di Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usa l'harness Microsoft Copilot con gli agenti basati su prompt (anteprima)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annuncio dell'harness Microsoft Copilot in Foundry (28 ottobre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harness Microsoft Copilot in Copilot Studio (anteprima)</a>

## Lezione precedente

[Introduzione agli agenti IA e ai casi d'uso degli agenti](../01-intro-to-ai-agents/README.md)

## Lezione successiva

[Comprendere i modelli di progettazione agentica](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->