[![Esplorazione dei framework per agenti IA](../../../translated_images/it/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# Esplorare i framework per agenti IA

I framework per agenti IA sono piattaforme software progettate per semplificare la creazione, la distribuzione e la gestione degli agenti IA. Forniscono agli sviluppatori componenti predefiniti, astrazioni e strumenti che rendono più snello lo sviluppo di sistemi IA complessi.

Questi framework aiutano gli sviluppatori a concentrarsi sugli aspetti distintivi delle loro applicazioni, offrendo approcci standardizzati alle sfide comuni nello sviluppo di agenti IA. Migliorano la scalabilità, l’accessibilità e l’efficienza nella creazione di sistemi IA.

## Introduzione 

Questa lezione tratterà:

- Cosa sono i framework per agenti IA e quali risultati permettono agli sviluppatori di ottenere?
- In che modo i team possono usarli per creare rapidamente prototipi, iterare e migliorare le capacità dei propri agenti?
- Quali sono le differenze tra i framework e gli strumenti creati da Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrare direttamente gli strumenti del mio ecosistema Azure esistente oppure mi servono soluzioni autonome?
- Che cos’è Microsoft Foundry Agent Service e in che modo mi è utile?
- Quali tipi di agenti Microsoft sono adatti alle tue esigenze e in che modo l’harness Microsoft Copilot (in anteprima) modifica il runtime?

## Obiettivi di apprendimento

Gli obiettivi di questa lezione sono aiutarti a comprendere:

- Il ruolo dei framework per agenti IA nello sviluppo dell’IA.
- Come sfruttare i framework per agenti IA per creare agenti intelligenti.
- Le funzionalità chiave offerte dai framework per agenti IA.
- Le differenze tra Microsoft Agent Framework e Microsoft Foundry Agent Service.
- Come scegliere i tipi di agenti Microsoft in base a chi gestisce l’orchestrazione e il runtime e come distinguere un tipo di agente dall’harness Microsoft Copilot (in anteprima).

## Cosa sono i framework per agenti IA e cosa consentono agli sviluppatori di fare?

I framework IA tradizionali possono aiutarti a integrare l’IA nelle tue app e a migliorarle nei seguenti modi:

- **Personalizzazione**: L’IA può analizzare il comportamento e le preferenze degli utenti per fornire consigli, contenuti ed esperienze personalizzati.
Esempio: i servizi di streaming come Netflix usano l’IA per suggerire film e programmi in base alla cronologia di visualizzazione, aumentando il coinvolgimento e la soddisfazione degli utenti.
- **Automazione ed efficienza**: L’IA può automatizzare le attività ripetitive, semplificare i flussi di lavoro e migliorare l’efficienza operativa.
Esempio: le app di assistenza clienti usano chatbot basati sull’IA per gestire le richieste più comuni, riducendo i tempi di risposta e lasciando agli operatori umani più tempo per i problemi complessi.
- **Esperienza utente migliorata**: L’IA può migliorare l’esperienza utente complessiva offrendo funzionalità intelligenti come il riconoscimento vocale, l’elaborazione del linguaggio naturale e il testo predittivo.
Esempio: gli assistenti virtuali come Siri e Google Assistant usano l’IA per comprendere e rispondere ai comandi vocali, semplificando l’interazione degli utenti con i propri dispositivi.

### Sembra tutto fantastico, vero? Allora perché abbiamo bisogno di framework per agenti IA?

I framework per agenti IA offrono qualcosa di più rispetto ai semplici framework IA. Sono progettati per consentire la creazione di agenti intelligenti in grado di interagire con gli utenti, con altri agenti e con l’ambiente per raggiungere obiettivi specifici. Questi agenti possono comportarsi autonomamente, prendere decisioni e adattarsi alle condizioni mutevoli. Vediamo alcune funzionalità chiave offerte dai framework per agenti IA:

- **Collaborazione e coordinamento tra agenti**: Consentono di creare più agenti IA che possono collaborare, comunicare e coordinarsi per risolvere attività complesse.
- **Automazione e gestione delle attività**: Offrono meccanismi per automatizzare flussi di lavoro articolati in più passaggi, delegare attività e gestirle dinamicamente tra gli agenti.
- **Comprensione del contesto e adattamento**: Forniscono agli agenti la capacità di comprendere il contesto, adattarsi agli ambienti mutevoli e prendere decisioni basate su informazioni in tempo reale.

In sintesi, gli agenti ti permettono di fare di più, portare l’automazione a un livello superiore e creare sistemi più intelligenti, capaci di adattarsi e apprendere dall’ambiente.

## Come creare rapidamente prototipi, iterare e migliorare le capacità degli agenti?

Il settore è in rapida evoluzione, ma molti framework per agenti IA condividono alcuni elementi che possono aiutarti a creare rapidamente prototipi e iterare: componenti modulari, strumenti di collaborazione e apprendimento in tempo reale. Vediamoli nel dettaglio:

- **Usa componenti modulari**: Gli SDK per l’IA offrono componenti predefiniti, come connettori per IA e memoria, chiamate a funzioni tramite linguaggio naturale o plug-in di codice, modelli di prompt e altro ancora.
- **Sfrutta gli strumenti di collaborazione**: Progetta agenti con ruoli e attività specifici, così da poter testare e perfezionare i flussi di lavoro collaborativi.
- **Apprendi in tempo reale**: Implementa cicli di feedback in cui gli agenti apprendono dalle interazioni e modificano dinamicamente il proprio comportamento.

### Usa componenti modulari

SDK come Microsoft Agent Framework offrono componenti predefiniti, tra cui connettori IA, definizioni di strumenti e gestione degli agenti.

**Come possono usarli i team**: I team possono assemblare rapidamente questi componenti per creare un prototipo funzionante senza partire da zero, sperimentando e iterando velocemente.

**Come funziona nella pratica**: Puoi usare un parser predefinito per estrarre informazioni dall’input dell’utente, un modulo di memoria per archiviare e recuperare dati e un generatore di prompt per interagire con gli utenti, senza dover creare questi componenti da zero.

**Codice di esempio**. Vediamo un esempio di come usare Microsoft Agent Framework con `FoundryChatClient` per fare in modo che il modello risponda all’input dell’utente chiamando uno strumento:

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

Questo esempio mostra come sfruttare un parser predefinito per estrarre informazioni chiave dall’input dell’utente, come l’origine, la destinazione e la data di una richiesta di prenotazione di un volo. Questo approccio modulare ti consente di concentrarti sulla logica di alto livello.

### Sfrutta gli strumenti di collaborazione

Framework come Microsoft Agent Framework facilitano la creazione di più agenti in grado di collaborare.

**Come possono usarli i team**: I team possono progettare agenti con ruoli e attività specifici, così da poter testare e perfezionare i flussi di lavoro collaborativi e migliorare l’efficienza complessiva del sistema.

**Come funziona nella pratica**: Puoi creare un gruppo di agenti in cui ciascun agente ha una funzione specializzata, come il recupero dei dati, l’analisi o il processo decisionale. Gli agenti possono comunicare e condividere informazioni per raggiungere un obiettivo comune, ad esempio rispondere alla domanda di un utente o completare un’attività.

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

Il codice precedente mostra come creare un’attività che coinvolge più agenti che collaborano per analizzare i dati. Ogni agente svolge una funzione specifica e l’attività viene eseguita coordinando gli agenti per ottenere il risultato desiderato. Creando agenti dedicati con ruoli specializzati, puoi migliorare l’efficienza e le prestazioni delle attività.

### Apprendi in tempo reale

I framework avanzati offrono funzionalità per comprendere e adattarsi al contesto in tempo reale.

**Come possono usarli i team**: I team possono implementare cicli di feedback in cui gli agenti apprendono dalle interazioni e modificano dinamicamente il proprio comportamento, migliorando e perfezionando continuamente le proprie capacità.

**Come funziona nella pratica**: Gli agenti possono analizzare il feedback degli utenti, i dati ambientali e i risultati delle attività per aggiornare la propria base di conoscenze, modificare gli algoritmi decisionali e migliorare le prestazioni nel tempo. Questo processo di apprendimento iterativo consente agli agenti di adattarsi alle condizioni mutevoli e alle preferenze degli utenti, aumentando l’efficacia complessiva del sistema.

## Quali sono le differenze tra Microsoft Agent Framework e Microsoft Foundry Agent Service?

Esistono molti modi per confrontare questi approcci, ma vediamo alcune differenze chiave in termini di progettazione, funzionalità e casi d’uso previsti:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework fornisce SDK per creare agenti e flussi di lavoro multi-agente. `FoundryChatClient` collega l’applicazione a una distribuzione di modello in un progetto Foundry; non crea né pubblica un agente gestito da Foundry. Il codice e gli strumenti vengono eseguiti nel processo chiamante e l’identità Azure consente l’accesso senza chiavi.

**Casi d’uso**: Creazione di agenti IA pronti per la produzione, con uso di strumenti, flussi di lavoro articolati in più passaggi e scenari di integrazione aziendale.

Ecco alcuni concetti fondamentali importanti di Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` è il client del modello. La chiamata a `provider.as_agent()` crea un agente Agent Framework nell’applicazione, configurato con un nome, istruzioni e strumenti. L’agente può:
  - **Elaborare i messaggi degli utenti** e generare risposte usando una distribuzione di modello nel progetto Foundry.
  - **Chiamare strumenti** automaticamente in base al contesto della conversazione.
  - **Continuare una conversazione** quando l’applicazione riutilizza lo stesso thread.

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

- **Strumenti**. Il framework consente di definire strumenti come funzioni Python che l’agente può richiamare automaticamente. Gli strumenti vengono registrati al momento della creazione dell’agente:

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

- **Integrazione con Azure Identity**. Il framework usa `AzureCliCredential` (o `DefaultAzureCredential`) per un’autenticazione sicura e senza chiavi, eliminando la necessità di gestire direttamente le chiavi API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (precedentemente Azure AI Agent Service) è una piattaforma gestita per creare, distribuire e scalare agenti. Supporta agenti prompt, agenti prompt basati su voce e agenti ospitati, con modelli e strumenti supportati da Microsoft Foundry.

Foundry offre identità, scalabilità e osservabilità. Il tipo di agente scelto determina se Foundry gestisce l’orchestrazione oppure esegue il codice dell’agente.

Il notebook Python principale esegue l’agente nel kernel e invia richieste all’API Responses del progetto. Per eseguire l’agente in Foundry, crea un agente prompt gestito oppure distribuisci il codice del framework come agente ospitato.

### Creare un agente prompt gestito

A differenza di `provider.as_agent()`, `project.agents.create_version()` salva nel progetto una definizione con versione. Questo esempio usa la configurazione di [Configurazione del corso](../00-course-setup/README.md). Pone due domande a un assistente per la scelta del menu nella stessa conversazione, poi elimina la conversazione e la versione creata.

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

### Creare un agente prompt con l’harness Microsoft Copilot (in anteprima)

L’harness è un runtime facoltativo per un **nuovo agente prompt**, non un altro tipo di agente. Esegui l’ [esempio di creazione e invocazione dell’harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) dalla radice del repository dopo aver completato la [Configurazione del corso](../00-course-setup/README.md). Usa l’endpoint del progetto e la distribuzione del modello in `.env`, crea un agente prompt con un nome univoco, lo richiama tramite un client Responses con ambito agente e poi elimina la conversazione e l’agente.

L’esempio chiede all’harness di creare e leggere un itinerario di fantasia nel proprio spazio di lavoro isolato. Gli strumenti integrati dello spazio di lavoro sono abilitati per impostazione predefinita, ma la disponibilità di modelli e strumenti dipende dall’area del progetto e dai criteri del servizio. Il progetto necessita del ruolo **Utente Foundry**, e il modello deve supportare il ragionamento e le chiamate agli strumenti in un’area che supporti l’harness. Le funzionalità in anteprima possono cambiare e Microsoft non consiglia l’harness Foundry in anteprima per la produzione. L’harness richiede una conversazione esplicita e l’endpoint con ambito agente; non sostituirlo con l’endpoint Responses a livello di progetto o con `previous_response_id`.

### Distribuire un agente ospitato

Un agente ospitato esegue il codice del framework in Foundry. A differenza dell’esempio precedente con agente prompt, questo percorso prepara e distribuisce il codice dell’applicazione e richiede il ruolo **Responsabile progetto Foundry** un progetto compatibile con il modello/e prerequisiti per gli agenti ospitati, come Application Insights. Segui la [guida introduttiva agli agenti ospitati](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e il relativo [esempio Responses di Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) per un flusso di lavoro aggiornato completo, dalla creazione e distribuzione all’invocazione e alla pulizia.

L’host [Lesson 14 LangGraph Responses](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) esistente mostra come il codice del framework possa gestire localmente il protocollo Responses; da solo, non costituisce una distribuzione Foundry. Consulta [Lesson 16](../16-deploying-scalable-agents/README.md) per i modelli di distribuzione in produzione.

### Concetti fondamentali

- **Versione dell’agente**: il modello, le istruzioni e gli strumenti archiviati in Foundry. Fare riferimento all’agente per nome consente al servizio di usare tale definizione a ogni turno.
- **Conversazione**: la cronologia lato servizio condivisa da entrambe le chiamate. Riutilizzando il relativo ID, l’assistente per la scelta del menu può capire a cosa si riferisce «lo».
- **Risposta**: il risultato di un turno, che può includere testo e chiamate agli strumenti. Leggi `output_text` per ottenere una risposta testuale.

Consulta la [guida introduttiva agli agenti prompt di Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) per informazioni sul ciclo di vita del servizio e per esempi in altri linguaggi.

**Casi d’uso**: Microsoft Foundry Agent Service è progettato per applicazioni aziendali che richiedono una distribuzione di agenti IA sicura, scalabile e flessibile.

## Qual è la differenza tra questi approcci?
 
È vero che sembrano sovrapporsi, ma presentano alcune differenze chiave in termini di progettazione, funzionalità e casi d’uso previsti:
 
- **Microsoft Agent Framework (MAF)**: È un SDK pronto per la produzione, per creare agenti IA. Fornisce un’API semplificata per creare agenti con chiamate agli strumenti, gestione delle conversazioni e integrazione con Azure Identity.
- **Microsoft Foundry Agent Service**: È una piattaforma e un servizio di distribuzione per agenti in Microsoft Foundry. Offre connettività integrata a servizi come Azure OpenAI, Azure AI Search, Bing Search e l’esecuzione di codice.
 
Non sai ancora quale scegliere?

### Casi d’uso
 
Vediamo se possiamo aiutarti esaminando alcuni casi d’uso comuni:
 
> D: Sto creando applicazioni di agenti IA per la produzione e voglio iniziare rapidamente
>

>R: Microsoft Agent Framework è un’ottima scelta. Fornisce un’API semplice e in stile Python tramite `FoundryChatClient` che consente di definire agenti con strumenti e istruzioni usando solo poche righe di codice.

>D: Ho bisogno di una distribuzione di livello aziendale con integrazioni Azure come Search ed esecuzione di codice
>
> R: Microsoft Foundry Agent Service è la soluzione più adatta. È un servizio di piattaforma che offre funzionalità integrate per più modelli, Azure AI Search, Bing Search e Azure Functions. Semplifica la creazione di agenti nel Foundry Portal e la loro distribuzione su larga scala.
 
> D: Sono ancora confuso, dimmi solo un'opzione
>
> R: Inizia con Microsoft Agent Framework per creare i tuoi agenti, poi usa Microsoft Foundry Agent Service quando devi distribuirli e scalarli in produzione. Questo approccio ti permette di iterare rapidamente sulla logica degli agenti, mantenendo un percorso chiaro verso la distribuzione aziendale.
 
Riepiloghiamo le differenze principali in una tabella:

| Framework | Obiettivo | Concetti fondamentali | Casi d'uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK per agenti semplificato con chiamate agli strumenti | Agenti, strumenti, identità Azure | Creazione di agenti IA, uso degli strumenti, flussi di lavoro in più passaggi |
| Microsoft Foundry Agent Service | Modelli flessibili, sicurezza aziendale, generazione di codice, chiamate agli strumenti | Modularità, collaborazione, orchestrazione dei processi | Distribuzione di agenti IA sicura, scalabile e flessibile |

## Tipi di agenti Microsoft in breve

Microsoft classifica gli agenti in base alla piattaforma, quindi la stessa parola può indicare scelte diverse. Parti da una domanda: **chi gestisce l'orchestrazione e il runtime: Microsoft o tu?** L'orchestrazione determina cosa succede dopo: chiamare un modello, usare uno strumento o delegare il lavoro. Il runtime è l'ambiente che esegue questi passaggi.

Tieni questa domanda distinta dai tipi di agenti basati sul comportamento trattati nella Lezione 01. Un assistente di viaggio basato su obiettivi potrebbe usare diverse piattaforme Microsoft. Qui scegli come creare ed eseguire l'agente, non ne modifichi l'obiettivo. Decidi prima quanto dell'esecuzione dell'agente vuoi gestire, poi confronta le opzioni della piattaforma.

### Microsoft 365 Copilot

Se gli utenti lavorano in Microsoft 365 Copilot, scegli se estendere il motore di Copilot o collegare un agente con un proprio motore. Entrambi gli approcci possono portare un agente negli strumenti di lavoro delle persone; la differenza importante è chi controlla i modelli e l'orchestrazione.

| Tipo | Descrizione | Chi lo esegue | Strumenti di creazione |
| --- | --- | --- | --- |
| Agente dichiarativo | Aggiunge le tue istruzioni, conoscenze e azioni all'orchestratore e ai modelli di Copilot. Eredita i requisiti di sicurezza, conformità e IA responsabile di Microsoft 365. | Microsoft gestisce il motore in Microsoft 365. Non è necessario un hosting aggiuntivo per l'agente. | Agent Builder o Copilot Studio; Work IQ Dev Tools è l'opzione attualmente consigliata per gli scenari supportati di sviluppo professionale con codice. |
| Agente con motore personalizzato | Ti consente di scegliere modelli, orchestrazione, conoscenze e competenze per scenari complessi, autonomi o da agente ad agente. | Il motore scelto viene eseguito al di fuori dell'orchestrazione integrata di Copilot. Le soluzioni personalizzate richiedono hosting esterno a Microsoft 365; Copilot Studio offre un'opzione gestita. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Non scegliere solo in base all'app in cui compare l'agente. Un'esperienza in Teams o Outlook non significa automaticamente che si tratti di un agente dichiarativo. Se per quell'esperienza ti servono modelli e orchestrazione personalizzati, valuta invece un agente con motore personalizzato. Con un motore personalizzato, sei anche responsabile di garantire che la soluzione soddisfi i requisiti di sicurezza, conformità e IA responsabile.

### Microsoft Foundry Agent Service

In Azure, Foundry Agent Service offre una scelta simile tra configurazione e codice. Scegli un agente basato su prompt quando bastano istruzioni, un modello e strumenti per descrivere ciò che ti serve. Scegli un agente ospitato quando l'applicazione deve fornire il framework e l'orchestrazione.

| Tipo | Descrizione | Chi lo esegue | Sceglilo quando |
| --- | --- | --- | --- |
| Agente basato su prompt | Configurazione versionata di modello, istruzioni e strumenti, richiamata tramite Responses API. | Foundry gestisce l'orchestrazione e il runtime. | Vuoi il percorso più rapido senza distribuire codice di orchestrazione. |
| Agente basato su prompt con harness Microsoft Copilot (anteprima) | Lo stesso tipo di agente basato su prompt, con un runtime harness gestito facoltativo. | Foundry gestisce l'harness e il relativo spazio di lavoro isolato. | Ti servono operazioni supportate in più passaggi su file, strumenti o competenze e accetti le limitazioni dell'anteprima. |
| Agente vocale basato su prompt | Agente vocale in tempo reale connesso tramite Voice Live. | Foundry gestisce l'orchestrazione vocale. | Ti servono interazioni vocali senza ospitare l'orchestrazione vocale. |
| Agente ospitato | Il tuo codice e framework, ad esempio Microsoft Agent Framework o LangGraph, eseguito in un container. | Gestisci la logica dell'agente; Foundry fornisce endpoint, identità, scalabilità e osservabilità. | Ti servono un framework, uno stato, un middleware o un'orchestrazione multiagente personalizzati. Questo è il percorso di distribuzione per il codice Agent Framework del corso. |

Chiamare Foundry non richiede un agente salvato. Se l'applicazione fornisce modello, istruzioni e strumenti a ogni richiesta, chiama direttamente Responses API. Distingui questa opzione da un agente basato su prompt salvato: la definizione dell'agente risiede nell'applicazione, non in una risorsa agente versionata di Foundry.

> [!NOTE]
> Flussi di lavoro dichiarativi di Foundry (anteprima) ritirati il 1° dicembre 2026. Usa invece l'orchestrazione basata su codice con Microsoft Agent Framework. Questo ritiro non influisce sull'orchestrazione basata su codice negli agenti ospitati. Consulta le [istruzioni per la migrazione dei flussi di lavoro](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harness Microsoft Copilot: un runtime, non un nuovo tipo di agente

Un harness è il motore che circonda il modello e gestisce il ciclo dell'agente. L' **harness Microsoft Copilot (anteprima)** decide il passaggio successivo durante l'esecuzione, chiama gli strumenti, applica le competenze, lavora con i file in una sandbox e delega le attività ai sottoagenti. Microsoft gestisce il ciclo e la sandbox; tu fornisci conoscenze, competenze e strumenti.

**In Foundry (l'anteprima pubblica)**, annunciata il 28 ottobre 2026, l'harness è un runtime facoltativo per gli agenti basati su prompt. La risorsa rimane un agente basato su prompt e continui a richiamarla tramite Responses API. La selezione di questo runtime non trasforma l'agente in un agente ospitato.

Aggiunge strumenti integrati per file system, shell, recupero dal Web e sottoagenti, insieme agli strumenti MCP supportati e a competenze riutilizzabili organizzate in cartelle con `SKILL.md`. Ogni conversazione riceve uno spazio di lavoro isolato in una sandbox. Collega questo concetto all' [ingegneria del contesto nella Lezione 12](../12-context-engineering/README.md): le competenze forniscono all'agente procedure riutilizzabili e il contesto di supporto per il suo lavoro.

**In Copilot Studio (anteprima)**, l'harness è un'alternativa a quello standard. Descrivi l'agente in linguaggio naturale invece di creare argomenti di conversazione espliciti. Le competenze sostituiscono gli strumenti dei prompt, gli hook sostituiscono gli argomenti e l'interprete di codice è integrato. La memoria (in anteprima) aggiunge il contesto delle interazioni precedenti; consulta la [Lezione 13](../13-agent-memory/README.md) per i concetti fondamentali sulla memoria. La creazione, il test, la valutazione e l'uso di questi agenti possono comportare il consumo di Copilot Credits con la fatturazione basata sull'utilizzo.

Verifica i limiti dell'anteprima prima di scegliere questa opzione. In Foundry, seleziona l'harness solo al momento della creazione dell'agente: non puoi passare a un harness diverso per un agente esistente e non è supportato l'uso di modelli propri. Anche in Copilot Studio la scelta avviene durante la creazione, ma la documentazione attuale supporta la creazione di un agente basato sull'harness a partire da un agente con harness standard; non è supportato il passaggio inverso. Non dare per scontato che le opzioni di migrazione siano identiche nelle due piattaforme. Microsoft sconsiglia l'anteprima dell'harness di Foundry per i carichi di lavoro di produzione.

### Quale dovrei scegliere?

> D: Il mio agente è in Teams o Outlook e voglio che Microsoft gestisca tutto.
>
> R: Scegli un agente dichiarativo che usa il motore di Microsoft 365 Copilot.

> D: Voglio l'agente governato più rapido in Azure.
>
> R: Inizia con un agente basato su prompt di Foundry.

> D: Il mio agente basato su prompt deve eseguire attività in più passaggi su file, strumenti e competenze, e l'anteprima va bene.
>
> R: Valuta un agente basato su prompt con l'harness Microsoft Copilot (anteprima).

> D: Mi servono un framework, uno stato, un middleware o un'orchestrazione multiagente personalizzati.
>
> R: Scegli un agente ospitato di Foundry.

> D: Mi servono modelli e orchestrazione personalizzati, ma gli utenti interagiscono con l'agente in Microsoft 365 Copilot.
>
> R: Scegli un agente con motore personalizzato.

Regola pratica: **Vuoi che Microsoft gestisca il cervello? Agente dichiarativo o basato su prompt. Devi gestire tu il cervello? Agente con motore personalizzato o ospitato.** Qui, «cervello» significa orchestrazione, non solo selezione del modello.

### Verifica delle conoscenze

**1. L'harness Microsoft Copilot è un nuovo tipo di agente?**

<details>
<summary>Risposta</summary>

No. È una scelta di runtime; un agente basato su prompt di Foundry rimane tale.
</details>

**2. Quale tipo di agente Foundry distribuisce codice Microsoft Agent Framework?**

<details>
<summary>Risposta</summary>

Un agente ospitato.
</details>

**3. Quale tipo di agente Microsoft 365 usa l'orchestratore di Copilot?**

<details>
<summary>Risposta</summary>

Un agente dichiarativo.
</details>

## Posso integrare direttamente gli strumenti del mio ecosistema Azure esistente o mi servono soluzioni autonome?

La risposta è sì: puoi integrare direttamente gli strumenti del tuo ecosistema Azure esistente, soprattutto con Microsoft Foundry Agent Service, progettato per funzionare perfettamente con gli altri servizi Azure. Per esempio, puoi integrare Bing, Azure AI Search e Azure Functions. È disponibile anche un'integrazione approfondita con Microsoft Foundry.

Microsoft Agent Framework si integra anche con i servizi Azure tramite `FoundryChatClient` e l'identità Azure, consentendoti di chiamare direttamente i servizi Azure dagli strumenti dell'agente.

## Codice di esempio

Per il notebook di Foundry, completa i [passaggi di configurazione del corso e le verifiche di accesso](../00-course-setup/README.md#verify-your-setup). Il notebook separato di Azure OpenAI chiama direttamente un modello; un'esecuzione riuscita non verifica l'accesso al progetto Foundry.

- Esercizio nel portale: [Crea un agente in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Crea e richiama un agente basato su prompt di Foundry con l'harness Copilot (anteprima)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Distribuisci un agente Agent Framework ospitato](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Altre domande sui framework per agenti IA?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Riferimenti

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Panoramica di Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Confronto tra agenti dichiarativi e con motore personalizzato di Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Panoramica di Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti basati su prompt in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Distribuzione di un agente ospitato</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Esempio di agente ospitato di Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usare l'harness Microsoft Copilot con gli agenti basati su prompt (anteprima)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annuncio dell'harness Microsoft Copilot in Foundry (28 ottobre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harness Microsoft Copilot in Copilot Studio (anteprima)</a>

## Lezione precedente

[Introduzione agli agenti IA e ai casi d'uso degli agenti](../01-intro-to-ai-agents/README.md)

## Lezione successiva

[Comprendere i pattern di progettazione agentica](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->