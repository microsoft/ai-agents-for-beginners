[![Agenti IA affidabili](../../../translated_images/it/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# Creare agenti IA affidabili

## Introduzione

Questa lezione tratterà:

- Come creare e distribuire agenti IA sicuri ed efficaci
- Importanti considerazioni sulla sicurezza durante lo sviluppo di agenti IA.
- Come garantire la privacy dei dati e degli utenti durante lo sviluppo di agenti IA.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai come:

- Identificare e mitigare i rischi durante la creazione di agenti IA.
- Implementare misure di sicurezza per garantire una corretta gestione dei dati e degli accessi.
- Creare agenti IA che tutelino la privacy dei dati e offrano un’esperienza utente di qualità.

## Sicurezza

Esaminiamo innanzitutto come creare applicazioni agentiche sicure. Sicurezza significa che l’agente IA opera come previsto. In qualità di sviluppatori di applicazioni agentiche, abbiamo a disposizione metodi e strumenti per massimizzare la sicurezza:

### Creazione di un framework per i messaggi di sistema

Se hai mai creato un’applicazione IA utilizzando modelli linguistici di grandi dimensioni (LLM), conosci l’importanza di progettare un prompt o un messaggio di sistema robusto. Questi prompt stabiliscono le regole meta, le istruzioni e le linee guida che definiscono come l’LLM interagirà con l’utente e i dati.

Per gli agenti IA, il prompt di sistema è ancora più importante, poiché gli agenti IA necessitano di istruzioni molto specifiche per completare le attività che abbiamo progettato per loro.

Per creare prompt di sistema scalabili, possiamo utilizzare un framework per i messaggi di sistema per creare uno o più agenti nella nostra applicazione:

![Creazione di un framework per i messaggi di sistema](../../../translated_images/it/system-message-framework.3a97368c92d11d68.webp)

#### Passaggio 1: Crea un messaggio meta di sistema 

Il meta prompt verrà utilizzato da un LLM per generare i prompt di sistema per gli agenti che creiamo. Lo progettiamo come un modello, in modo da poter creare più agenti in modo efficiente, se necessario.

Ecco un esempio di messaggio meta di sistema che forniremmo all’LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Passaggio 2: Crea un prompt di base

Il passaggio successivo consiste nel creare un prompt di base che descriva l’agente IA. Dovresti includere il ruolo dell’agente, le attività che dovrà svolgere e qualsiasi altra sua responsabilità.

Ecco un esempio:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Passaggio 3: Fornisci all’LLM un messaggio di sistema di base

Ora possiamo ottimizzare questo messaggio di sistema fornendo il messaggio meta di sistema come messaggio di sistema e il nostro messaggio di sistema di base.

In questo modo otterremo un messaggio di sistema progettato meglio per guidare i nostri agenti IA:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Passaggio 4: Itera e migliora

Il vantaggio di questo framework per i messaggi di sistema è che consente di creare più facilmente messaggi di sistema per diversi agenti e di migliorarli nel tempo. È raro che un messaggio di sistema funzioni al primo tentativo per l’intero caso d’uso. La possibilità di apportare piccole modifiche e miglioramenti cambiando il messaggio di sistema di base e facendolo elaborare dal sistema ti consentirà di confrontare e valutare i risultati.

## Comprendere le minacce

Per creare agenti IA affidabili, è importante comprendere e mitigare i rischi e le minacce a cui è esposto il tuo agente IA. Esaminiamo solo alcune delle diverse minacce agli agenti IA e come pianificare e prepararsi al meglio per affrontarle.

![Comprendere le minacce](../../../translated_images/it/understanding-threats.89edeada8a97fc0f.webp)

### Attività e istruzioni

**Descrizione:** gli aggressori tentano di modificare le istruzioni o gli obiettivi dell’agente IA tramite prompt o manipolando gli input.

**Mitigazione**: esegui controlli di convalida e filtri di input per rilevare prompt potenzialmente pericolosi prima che vengano elaborati dall’agente IA. Poiché questi attacchi richiedono in genere interazioni frequenti con l’agente, limitare il numero di turni di una conversazione è un altro modo per prevenirli.

### Accesso a sistemi critici

**Descrizione**: se un agente IA ha accesso a sistemi e servizi che archiviano dati sensibili, gli aggressori possono compromettere la comunicazione tra l’agente e questi servizi. Gli attacchi possono essere diretti o tentativi indiretti di ottenere informazioni su questi sistemi tramite l’agente.

**Mitigazione**: gli agenti IA dovrebbero avere accesso ai sistemi solo quando necessario, per prevenire questi tipi di attacco. Anche la comunicazione tra l’agente e il sistema dovrebbe essere sicura. L’implementazione dell’autenticazione e del controllo degli accessi è un altro modo per proteggere queste informazioni.

### Sovraccarico di risorse e servizi

**Descrizione:** gli agenti IA possono accedere a diversi strumenti e servizi per completare le attività. Gli aggressori possono sfruttare questa capacità per attaccare tali servizi inviando un elevato volume di richieste tramite l’agente IA, causando potenzialmente guasti del sistema o costi elevati.

**Mitigazione:** implementa criteri per limitare il numero di richieste che un agente IA può inviare a un servizio. Limitare il numero di turni di conversazione e di richieste rivolte al tuo agente IA è un altro modo per prevenire questi tipi di attacco.

### Avvelenamento della knowledge base

**Descrizione:** questo tipo di attacco non prende di mira direttamente l’agente IA, ma la knowledge base e gli altri servizi che l’agente IA utilizzerà. Potrebbe comportare la corruzione dei dati o delle informazioni che l’agente IA utilizzerà per completare un’attività, portando a risposte distorte o indesiderate per l’utente.

**Mitigazione:** verifica regolarmente i dati che l’agente IA utilizzerà nei suoi flussi di lavoro. Assicurati che l’accesso a questi dati sia sicuro e che possano modificarli solo persone fidate, per evitare questo tipo di attacco.

### Errori a cascata

**Descrizione:** gli agenti IA accedono a vari strumenti e servizi per completare le attività. Gli errori causati dagli aggressori possono provocare guasti in altri sistemi a cui l’agente IA è connesso, rendendo l’attacco più esteso e più difficile da risolvere.

**Mitigazione**: un metodo per evitare questo problema consiste nel far operare l’agente IA in un ambiente limitato, ad esempio eseguendo le attività in un container Docker, per prevenire attacchi diretti al sistema. La creazione di meccanismi di fallback e di logiche di ripetizione dei tentativi quando alcuni sistemi rispondono con un errore è un altro modo per prevenire guasti più estesi del sistema.

## Intervento umano nel ciclo

Un altro modo efficace per creare sistemi di agenti IA affidabili è ricorrere all’intervento umano nel ciclo. In questo modo si crea un flusso in cui gli utenti possono fornire feedback agli agenti durante l’esecuzione. Gli utenti fungono essenzialmente da agenti in un sistema multi-agente, approvando o interrompendo il processo in corso.

![Intervento umano nel ciclo](../../../translated_images/it/human-in-the-loop.5f0068a678f62f4f.webp)

Ecco un frammento di codice che mostra come implementare questo concetto utilizzando Microsoft Agent Framework:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Conclusione

La creazione di agenti IA affidabili richiede una progettazione attenta, solide misure di sicurezza e un’iterazione continua. Implementando sistemi strutturati di meta prompting, comprendendo le potenziali minacce e applicando strategie di mitigazione, gli sviluppatori possono creare agenti IA sicuri ed efficaci. Inoltre, un approccio con intervento umano nel ciclo garantisce che gli agenti IA rimangano allineati alle esigenze degli utenti e riducano al minimo i rischi. Con la continua evoluzione dell’IA, mantenere un atteggiamento proattivo nei confronti della sicurezza, della privacy e delle considerazioni etiche sarà fondamentale per promuovere fiducia e affidabilità nei sistemi basati sull’IA.

## Esempi di codice

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): dimostrazione passo per passo del framework per i messaggi di sistema basato su meta prompt.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): approvazioni prima delle azioni, classificazione dei livelli di rischio e registrazione di audit per agenti affidabili.

### Hai altre domande sulla creazione di agenti IA affidabili?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare agli orari di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsabile per Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Valutazione e osservabilità in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Messaggi di sistema per la sicurezza</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Modello di valutazione dei rischi</a>

## Lezione precedente

[RAG agentico](../05-agentic-rag/README.md)

## Lezione successiva

[Modello di progettazione della pianificazione](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->