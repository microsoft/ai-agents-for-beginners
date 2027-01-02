[![Introduzione agli agenti IA](../../../translated_images/it/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# Introduzione agli agenti IA e ai relativi casi d’uso

Benvenuto al **Agenti IA per principianti** corso! Questo corso ti fornisce le conoscenze di base — e codice funzionante — per iniziare a creare agenti IA da zero.

Vieni a salutarci nella <a href="https://discord.gg/kzRShWzttr" target="_blank">community Discord di Azure AI</a> — è piena di studenti e sviluppatori IA pronti a rispondere alle tue domande.

Prima di iniziare a costruire, assicuriamoci di aver capito davvero che cosa *è* un agente IA e quando è opportuno usarne uno.

---

## Introduzione

In questa lezione vedremo:

- Che cosa sono gli agenti IA e quali tipi esistono
- Per quali tipi di attività gli agenti IA sono più indicati
- I componenti fondamentali che userai per progettare una soluzione agentica

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Spiegare che cos’è un agente IA e in che cosa si differenzia da una normale soluzione IA
- Sapere quando ricorrere a un agente IA (e quando no)
- Delineare la progettazione di una soluzione agentica di base per un problema reale

---

## Definizione degli agenti IA e tipologie di agenti IA

### Che cosa sono gli agenti IA?

Ecco un modo semplice per pensarci:

> **Gli agenti IA sono sistemi che consentono ai modelli linguistici di grandi dimensioni (LLM) di *agire concretamente* — fornendo loro strumenti e conoscenze per intervenire nel mondo, non solo rispondere ai prompt.**

Approfondiamo un po’:

- **Sistema** — Un agente IA non è un singolo elemento: è un insieme di componenti che lavorano insieme. Ogni agente ha tre elementi fondamentali:
  - **Ambiente** — Lo spazio in cui opera l’agente. Per un agente che prenota viaggi, sarebbe la piattaforma di prenotazione stessa.
  - **Sensori** — Il modo in cui l’agente rileva lo stato attuale del suo ambiente. Il nostro agente di viaggio potrebbe verificare la disponibilità degli hotel o i prezzi dei voli.
  - **Attuatori** — Il modo in cui l’agente agisce. L’agente di viaggio potrebbe prenotare una camera, inviare una conferma o annullare una prenotazione.

![Che cosa sono gli agenti IA?](../../../translated_images/it/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelli linguistici di grandi dimensioni** — Gli agenti esistevano già prima degli LLM, ma sono proprio gli LLM a rendere così potenti gli agenti moderni. Sono in grado di comprendere il linguaggio naturale, ragionare sul contesto e trasformare una richiesta vaga dell’utente in un piano d’azione concreto.

- **Esecuzione di azioni** — Senza un sistema agentico, un LLM si limita a generare testo. All’interno di un sistema agentico, invece, l’LLM può *eseguire* passaggi — ad esempio cercare in un database, chiamare un’API o inviare un messaggio.

- **Accesso agli strumenti** — Gli strumenti che l’agente può usare dipendono da (1) l’ambiente in cui viene eseguito e da (2) ciò che lo sviluppatore ha scelto di mettergli a disposizione. Un agente di viaggio potrebbe poter cercare voli, ma non modificare i dati dei clienti: tutto dipende da ciò che colleghi.

- **Memoria e conoscenze** — Gli agenti possono avere una memoria a breve termine (la conversazione in corso) e una memoria a lungo termine (un database dei clienti, le interazioni passate). L’agente di viaggio potrebbe «ricordare» che preferisci i posti vicino al finestrino.

---

### Le diverse tipologie di agenti IA

Non tutti gli agenti sono uguali. Ecco una panoramica delle principali tipologie, usando come esempio ricorrente un agente che prenota viaggi:

| **Tipo di agente** | **Funzionamento** | **Esempio di agente di viaggio** |
|---|---|---|
| **Agenti a riflesso semplice** | Seguono regole predefinite: nessuna memoria né pianificazione. | Rilevano un’email di reclamo → la inoltrano al servizio clienti. Tutto qui. |
| **Agenti a riflesso basati su modello** | Mantengono un modello interno del mondo e lo aggiornano man mano che le cose cambiano. | Monitorano i prezzi storici dei voli e segnalano le tratte che diventano improvvisamente costose. |
| **Agenti basati su obiettivi** | Hanno un obiettivo e stabiliscono come raggiungerlo, passo dopo passo. | Prenotano un viaggio completo (voli, auto, hotel) partendo dalla tua posizione attuale per portarti a destinazione. |
| **Agenti basati sull’utilità** | Non si limitano a trovare *una* soluzione: trovano la *migliore* valutando i compromessi. | Bilanciano costi e comodità per trovare il viaggio che soddisfa al meglio le tue preferenze. |
| **Agenti che apprendono** | Migliorano nel tempo imparando dai feedback. | Adattano i consigli per le prenotazioni future in base ai risultati dei sondaggi dopo il viaggio. |
| **Agenti gerarchici** | Un agente di alto livello suddivide il lavoro in sottoattività e le delega ad agenti di livello inferiore. | Una richiesta di «annullare il viaggio» viene suddivisa in: annullare il volo, l’hotel e il noleggio dell’auto, ciascuno gestito da un sottoagente. |
| **Sistemi multi-agente (MAS)** | Più agenti indipendenti che collaborano (o competono). | Collaborazione: agenti distinti si occupano di hotel, voli e intrattenimento. Competizione: più agenti competono per prenotare camere d’albergo al miglior prezzo. |

Anche le piattaforme Microsoft classificano gli agenti in base a chi gestisce l’orchestrazione, cioè la logica che decide quale passaggio eseguire successivamente. Queste scelte di piattaforma sono distinte dalle tipologie basate sul comportamento descritte sopra: il tuo assistente di viaggio potrebbe usare l’orchestrazione Microsoft oppure il tuo codice. Confronta le opzioni in [Panoramica delle tipologie di agenti Microsoft nella lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando usare gli agenti IA

Il fatto che tu *possa* usare un agente IA non significa che tu debba sempre *farlo*. Ecco le situazioni in cui gli agenti danno il meglio:

![Quando usare gli agenti IA?](../../../translated_images/it/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemi aperti** — Quando i passaggi per risolvere un problema non possono essere programmati in anticipo. Serve che l’LLM determini dinamicamente il percorso da seguire.
- **Processi articolati in più passaggi** — Attività che richiedono l’uso di strumenti per più turni, non una singola ricerca o generazione.
- **Miglioramento nel tempo** — Quando vuoi che il sistema diventi più intelligente in base ai feedback degli utenti o ai segnali dell’ambiente.

Approfondiremo quando (e quando *non*) usare gli agenti IA nella lezione **Creare agenti IA affidabili** più avanti nel corso.

---

## Fondamenti delle soluzioni agentiche

### Sviluppo degli agenti

La prima cosa da fare quando si crea un agente è definire *che cosa può fare* — i suoi strumenti, le sue azioni e i suoi comportamenti.

In questo corso useremo il **Microsoft Foundry Agent Service** come piattaforma principale. Supporta:

- Modelli di provider come OpenAI, Mistral e Meta (Llama)
- Dati concessi in licenza da provider come Tripadvisor
- Definizioni standardizzate degli strumenti OpenAPI 3.0

### Modelli agentici

Comunichi con gli LLM tramite prompt. Con gli agenti, non è sempre possibile creare manualmente ogni prompt: l’agente deve agire attraverso numerosi passaggi. È qui che entrano in gioco i **modelli agentici** . Sono strategie riutilizzabili per formulare prompt e orchestrare gli LLM in modo più scalabile e affidabile.

Questo corso si basa sui modelli agentici più comuni e utili.

### Framework agentici

I framework agentici forniscono agli sviluppatori modelli, strumenti e infrastrutture già pronti per creare agenti. Semplificano le seguenti attività:

- Collegare strumenti e funzionalità
- Osservare che cosa sta facendo l’agente (e correggere gli errori quando qualcosa va storto)
- Collaborare tra più agenti

In questo corso ci concentreremo sul **Microsoft Agent Framework (MAF)** per creare agenti pronti per l’uso in produzione.

---

## Esempi di codice

Prima di eseguire il notebook Python, completa i [passaggi di configurazione del corso e di accesso](../00-course-setup/README.md#verify-your-setup). È sufficiente un account Microsoft personale con accesso al progetto Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Hai domande?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per entrare in contatto con altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte dalla community alle tue domande sugli agenti IA.


---

## Test rapido di questo agente (Facoltativo)

Dopo aver imparato a distribuire gli agenti nella [Lezione 16](../16-deploying-scalable-agents/README.md), puoi aggiungere un rapido controllo dello stato dopo la distribuzione per `TravelAgent` questa lezione usando il catalogo già pronto [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) per scoprire come eseguirlo.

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