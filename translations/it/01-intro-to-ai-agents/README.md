[![Introduzione agli agenti IA](../../../translated_images/it/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_

# Introduzione agli agenti IA e ai casi d'uso degli agenti

Benvenuto al corso **Agenti IA per principianti**! Questo corso ti fornisce le conoscenze fondamentali — e codice funzionante — per iniziare a creare agenti IA da zero.

Vieni a salutarci nella <a href="https://discord.gg/kzRShWzttr" target="_blank">community Azure AI su Discord</a> — è piena di studenti e sviluppatori IA pronti a rispondere alle tue domande.

Prima di iniziare a creare, assicuriamoci di capire davvero che cosa *è* un agente IA e quando è opportuno usarne uno.

---

## Introduzione

Questa lezione tratta:

- Che cosa sono gli agenti IA e quali tipi esistono
- Per quali tipi di attività gli agenti IA sono più indicati
- Gli elementi fondamentali che userai nella progettazione di una soluzione agentica

## Obiettivi di apprendimento

Al termine di questa lezione, dovresti essere in grado di:

- Spiegare che cos'è un agente IA e in che modo si differenzia da una normale soluzione IA
- Sapere quando ricorrere a un agente IA (e quando no)
- Abbozzare la progettazione di una soluzione agentica di base per un problema concreto

---

## Definizione degli agenti IA e tipologie di agenti IA

### Che cosa sono gli agenti IA?

Ecco un modo semplice per pensarci:

> **Gli agenti IA sono sistemi che permettono ai modelli linguistici di grandi dimensioni (LLM) di *fare davvero delle cose*, fornendo loro strumenti e conoscenze per agire nel mondo, non solo per rispondere ai prompt.**

Approfondiamo un po':

- **Sistema** — Un agente IA non è una singola cosa. È un insieme di componenti che lavorano insieme. Al suo interno, ogni agente ha tre elementi:
  - **Ambiente** — Lo spazio in cui opera l'agente. Per un agente di prenotazione viaggi, sarebbe la piattaforma di prenotazione stessa.
  - **Sensori** — Il modo in cui l'agente legge lo stato attuale del suo ambiente. Il nostro agente di viaggio potrebbe controllare la disponibilità degli hotel o i prezzi dei voli.
  - **Attuatori** — Il modo in cui l'agente agisce. L'agente di viaggio potrebbe prenotare una camera, inviare una conferma o annullare una prenotazione.

![Che cosa sono gli agenti IA?](../../../translated_images/it/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelli linguistici di grandi dimensioni** — Gli agenti esistevano già prima degli LLM, ma sono gli LLM a rendere così potenti gli agenti moderni. Possono comprendere il linguaggio naturale, ragionare sul contesto e trasformare una richiesta vaga dell'utente in un piano d'azione concreto.

- **Esecuzione di azioni** — Senza un sistema agentico, un LLM genera solo testo. All'interno di un sistema agentico, l'LLM può *eseguire* concretamente dei passaggi: cercare in un database, chiamare un'API, inviare un messaggio.

- **Accesso agli strumenti** — Gli strumenti che l'agente può usare dipendono da (1) l'ambiente in cui viene eseguito e (2) ciò che lo sviluppatore ha scelto di mettergli a disposizione. Un agente di viaggio potrebbe essere in grado di cercare voli, ma non di modificare i dati dei clienti: dipende tutto da ciò che configuri.

- **Memoria + conoscenze** — Gli agenti possono avere una memoria a breve termine (la conversazione in corso) e una memoria a lungo termine (un database dei clienti, le interazioni passate). L'agente di viaggio potrebbe "ricordare" che preferisci i posti vicino al finestrino.

---

### Le diverse tipologie di agenti IA

Non tutti gli agenti sono costruiti allo stesso modo. Ecco una panoramica delle principali tipologie, usando come esempio ricorrente un agente per la prenotazione di viaggi:

| **Tipo di agente** | **Che cosa fa** | **Esempio di agente di viaggio** |
|---|---|---|
| **Agenti a riflesso semplice** | Seguono regole codificate — nessuna memoria, nessuna pianificazione. | Riceve un'email di reclamo → la inoltra al servizio clienti. Tutto qui. |
| **Agenti a riflesso basati su modello** | Mantengono un modello interno del mondo e lo aggiornano quando le cose cambiano. | Tengono traccia dei prezzi storici dei voli e segnalano le rotte che diventano improvvisamente costose. |
| **Agenti basati su obiettivi** | Hanno un obiettivo in mente e stabiliscono come raggiungerlo passo dopo passo. | Prenotano un viaggio completo (voli, auto, hotel) dalla tua posizione attuale fino alla destinazione. |
| **Agenti basati sull'utilità** | Non trovano solo *una* soluzione: trovano la *migliore*, valutando i compromessi. | Bilanciano costo e comodità per trovare il viaggio con il punteggio più alto in base alle tue preferenze. |
| **Agenti con capacità di apprendimento** | Migliorano nel tempo imparando dai feedback. | Modificano i suggerimenti di prenotazione futuri in base ai risultati dei sondaggi compilati dopo il viaggio. |
| **Agenti gerarchici** | Un agente di livello superiore suddivide il lavoro in sottoattività e le delega ad agenti di livello inferiore. | Una richiesta di "annullare il viaggio" viene suddivisa in: annullare il volo, annullare l'hotel, annullare il noleggio auto — ogni attività è gestita da un sottoagente. |
| **Sistemi multi-agente (MAS)** | Più agenti indipendenti che lavorano insieme (o competono). | Cooperativo: agenti distinti si occupano di hotel, voli e intrattenimento. Competitivo: più agenti competono per riempire le camere d'hotel al miglior prezzo. |

Le piattaforme Microsoft classificano gli agenti anche in base a chi gestisce l'orchestrazione, ovvero la logica che decide quale passaggio eseguire successivamente. Queste scelte di piattaforma sono distinte dalle tipologie basate sul comportamento descritte sopra: il tuo assistente di viaggio potrebbe usare l'orchestrazione di Microsoft oppure il tuo codice. Confronta le opzioni in [Panoramica delle tipologie di agenti Microsoft nella Lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando usare gli agenti IA

Solo perché *puoi* usare un agente IA non significa che *dovresti* farlo sempre. Ecco le situazioni in cui gli agenti danno il meglio:

![Quando usare gli agenti IA?](../../../translated_images/it/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemi aperti** — Quando i passaggi per risolvere un problema non possono essere programmati in anticipo. Serve che l'LLM individui dinamicamente il percorso.
- **Processi in più passaggi** — Attività che richiedono l'uso di strumenti in più turni, non una semplice ricerca o generazione.
- **Miglioramento nel tempo** — Quando vuoi che il sistema diventi più intelligente in base ai feedback degli utenti o ai segnali ambientali.

Approfondiremo quando (e quando *non*) usare gli agenti IA nella lezione **Creare agenti IA affidabili**, più avanti nel corso.

---

## Fondamenti delle soluzioni agentiche

### Sviluppo degli agenti

La prima cosa da fare quando si crea un agente è definire *che cosa può fare*: i suoi strumenti, le sue azioni e i suoi comportamenti.

In questo corso usiamo **Microsoft Foundry Agent Service** come piattaforma principale. Supporta:

- Modelli di provider come OpenAI, Mistral e Meta (Llama)
- Dati con licenza di provider come Tripadvisor
- Definizioni standardizzate di strumenti OpenAPI 3.0

### Pattern agentici

Comunichi con gli LLM tramite prompt. Con gli agenti, non puoi sempre creare manualmente ogni prompt: l'agente deve agire attraverso molti passaggi. È qui che entrano in gioco i **pattern agentici**. Sono strategie riutilizzabili per formulare prompt e orchestrare gli LLM in modo più scalabile e affidabile.

Questo corso è strutturato intorno ai pattern agentici più comuni e utili.

### Framework agentici

I framework agentici forniscono agli sviluppatori modelli, strumenti e infrastrutture già pronti per creare agenti. Semplificano le seguenti attività:

- Collegare strumenti e funzionalità
- Osservare le attività dell'agente (e correggere gli errori quando qualcosa va storto)
- Collaborare con più agenti

In questo corso ci concentriamo su **Microsoft Agent Framework (MAF)** per creare agenti pronti per la produzione.

---

## Esempi di codice

Prima di eseguire il notebook Python, completa la [configurazione del corso e le verifiche di accesso](../00-course-setup/README.md#verify-your-setup). È sufficiente un account Microsoft personale con accesso al progetto Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Hai domande?

Unisciti a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per entrare in contatto con altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA dalla community.


---

## Test rapido di questo agente (facoltativo)

Dopo aver imparato a distribuire gli agenti nella [Lezione 16](../16-deploying-scalable-agents/README.md), puoi aggiungere un rapido controllo dello stato dopo la distribuzione per `TravelAgent` di questa lezione usando il catalogo già pronto [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) per sapere come eseguirlo.

---

## Lezione precedente

[Configurazione del corso](../00-course-setup/README.md)

## Lezione successiva

[Esplorazione dei framework agentici](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->