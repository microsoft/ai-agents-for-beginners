[![Introduzione agli Agenti AI](../../../translated_images/it/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Clicca sull'immagine sopra per guardare il video di questa lezione)_

# Introduzione agli Agenti AI e ai Casi d'Uso degli Agenti

Benvenuto al corso **Agenti AI per Principianti**! Questo corso ti fornisce le conoscenze fondamentali — e codice funzionante reale — per iniziare a costruire Agenti AI da zero.

Vieni a salutare nella <a href="https://discord.gg/kzRShWzttr" target="_blank">Community Discord di Azure AI</a> — è piena di studenti e costruttori di AI felici di rispondere alle domande.

Prima di iniziare a costruire, assicuriamoci di capire effettivamente cos'è un Agente AI e quando ha senso usarne uno.

---

## Introduzione

Questa lezione tratta:

- Cosa sono gli Agenti AI e i diversi tipi che esistono
- Per quali tipi di compiti gli Agenti AI sono più adatti
- I blocchi fondamentali che userai nella progettazione di una soluzione Agentica

## Obiettivi di Apprendimento

Al termine di questa lezione, dovresti essere in grado di:

- Spiegare cos'è un Agente AI e come differisce da una soluzione AI normale
- Sapere quando usare un Agente AI (e quando non usarlo)
- Abbozzare una progettazione base di una soluzione Agentica per un problema reale

---

## Definizione di Agenti AI e Tipi di Agenti AI

### Cosa sono gli Agenti AI?

Ecco un modo semplice per pensarci:

> **Gli Agenti AI sono sistemi che permettono ai Large Language Models (LLM) di *fare cose* — fornendo loro strumenti e conoscenze per agire nel mondo, non solo rispondere a richieste.**

Approfondiamo un po':

- **Sistema** — Un Agente AI non è solo una cosa singola. È una collezione di parti che lavorano insieme. Alla base, ogni agente ha tre componenti:
  - **Ambiente** — Lo spazio in cui l'agente opera. Per un agente di prenotazione viaggi, sarebbe la piattaforma di prenotazione stessa.
  - **Sensori** — Come l'agente legge lo stato attuale del suo ambiente. Il nostro agente di viaggio potrebbe controllare la disponibilità degli hotel o i prezzi dei voli.
  - **Attuatori** — Come l'agente agisce. L'agente di viaggio potrebbe prenotare una stanza, inviare una conferma o cancellare una prenotazione.

![Cosa Sono gli Agenti AI?](../../../translated_images/it/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Gli agenti esistevano prima degli LLM, ma sono gli LLM a rendere gli agenti moderni così potenti. Possono comprendere il linguaggio naturale, ragionare sul contesto, e trasformare una richiesta vaga dell'utente in un piano concreto d'azione.

- **Eseguire Azioni** — Senza un sistema agente, un LLM genera solo testo. All'interno di un sistema agente, l'LLM può effettivamente *eseguire* passaggi — cercare in un database, chiamare un'API, inviare un messaggio.

- **Accesso agli Strumenti** — Quali strumenti l'agente può usare dipende da (1) l'ambiente in cui opera e (2) cosa lo sviluppatore ha scelto di fornirgli. Un agente di viaggio potrebbe essere in grado di cercare voli ma non modificare i dati dei clienti — tutto dipende da come è configurato.

- **Memoria + Conoscenza** — Gli agenti possono avere memoria a breve termine (la conversazione corrente) e memoria a lungo termine (un database clienti, interazioni passate). L'agente di viaggio potrebbe "ricordare" che preferisci il posto vicino al finestrino.

---

### I Diversi Tipi di Agenti AI

Non tutti gli agenti sono costruiti allo stesso modo. Ecco una suddivisione dei tipi principali, usando un agente di prenotazione viaggi come esempio ricorrente:

| **Tipo di Agente** | **Cosa Fa** | **Esempio Agente di Viaggio** |
|---|---|---|
| **Agenti Riflessi Semplici** | Segue regole codificate — senza memoria, senza pianificazione. | Vede una email di reclamo → la inoltra al servizio clienti. Solo questo. |
| **Agenti Riflessi Basati su Modello** | Mantiene un modello interno del mondo e lo aggiorna quando le cose cambiano. | Tiene traccia dei prezzi storici dei voli e segnala rotte che improvvisamente diventano costose. |
| **Agenti Basati su Obiettivi** | Ha un obiettivo in mente e capisce come raggiungerlo passo dopo passo. | Prenota un viaggio completo (voli, auto, hotel) partendo dalla tua posizione corrente per arrivare a destinazione. |
| **Agenti Basati su Utilità** | Non trova solo *una* soluzione — trova la *migliore* valutando i compromessi. | Bilancia costo e convenienza per trovare il viaggio che meglio si adatta alle tue preferenze. |
| **Agenti Apprendenti** | Migliora nel tempo imparando dai feedback. | Adatta le raccomandazioni di prenotazione future in base ai risultati dei sondaggi post-viaggio. |
| **Agenti Gerarchici** | Un agente di alto livello divide il lavoro in sotto-compiti e li assegna ad agenti di livello inferiore. | Una richiesta di "annulla viaggio" viene divisa in: annulla volo, annulla hotel, annulla noleggio auto — ognuno gestito da un sub-agente. |
| **Sistemi Multi-Agente (MAS)** | Molti agenti indipendenti che lavorano insieme (o competono). | Cooperativi: agenti separati gestiscono hotel, voli e intrattenimento. Competitivi: più agenti competono per riempire camere d'hotel al miglior prezzo. |

Le piattaforme Microsoft classificano anche gli agenti in base a chi gestisce l'orchestrazione — la logica che decide quale passaggio esegue dopo. Queste scelte di piattaforma sono separate dai tipi basati sul comportamento sopra: il tuo assistente di viaggio potrebbe usare l'orchestrazione Microsoft o il tuo codice. Confronta le opzioni in [Tipi di agenti Microsoft in sintesi nella Lezione 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quando Usare gli Agenti AI

Solo perché *puoi* usare un Agente AI non significa che debba sempre essere usato. Ecco le situazioni in cui gli agenti brillano davvero:

![Quando usare gli Agenti AI?](../../../translated_images/it/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemi a Orizzonte Aperto** — Quando i passaggi per risolvere un problema non possono essere pre-programmati. Hai bisogno che l'LLM capisca il percorso dinamicamente.
- **Processi a Più Passi** — Compiti che richiedono di usare strumenti in diverse fasi, non solo una singola ricerca o generazione.
- **Miglioramento nel Tempo** — Quando vuoi che il sistema diventi più intelligente basandosi sui feedback degli utenti o segnali ambientali.

Approfondiremo quando (e quando *non*) usare gli Agenti AI nella lezione **Costruire Agenti AI Affidabili** più avanti nel corso.

---

## Nozioni di Base sulle Soluzioni Agentiche

### Sviluppo dell'Agente

La prima cosa da fare quando costruisci un agente è definire *cosa può fare* — i suoi strumenti, azioni e comportamenti.

In questo corso, usiamo il **Microsoft Foundry Agent Service** come piattaforma principale. Supporta:

- Modelli di provider come OpenAI, Mistral e Meta (Llama)
- Dati con licenza da provider come Tripadvisor
- Definizioni di strumenti standardizzate OpenAPI 3.0

### Pattern Agentici

Comunichi con gli LLM tramite prompt. Con gli agenti, non puoi sempre creare ogni prompt manualmente — l'agente deve agire su più passaggi. Qui entrano in gioco i **Pattern Agentici**. Sono strategie riutilizzabili per fare prompt e orchestrare gli LLM in modo più scalabile e affidabile.

Questo corso è strutturato intorno ai pattern agentici più comuni e utili.

### Framework Agentici

I Framework Agentici forniscono agli sviluppatori template pronti, strumenti e infrastruttura per costruire agenti. Rendono più facile:

- Collegare strumenti e capacità
- Osservare cosa sta facendo l'agente (e fare debug quando qualcosa va storto)
- Collaborare tra più agenti

In questo corso, ci concentriamo sul **Microsoft Agent Framework (MAF)** per costruire agenti pronti per la produzione.

---

## Esempi di Codice

Pronto a vederlo in azione? Ecco gli esempi di codice per questa lezione:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Hai Domande?

Unisciti al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per connetterti con altri studenti, partecipare alle ore d'ufficio e avere risposte alle tue domande sugli Agenti AI dalla community.


---

## Test Rapido di Questo Agente (Opzionale)

Una volta che sai come distribuire agenti in [Lezione 16](../16-deploying-scalable-agents/README.md), puoi aggiungere un controllo rapido di salute post-distribuzione per `TravelAgent` di questa lezione con il catalogo pronto [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Vedi [`tests/README.md`](../tests/README.md) per come eseguirlo.

---

## Lezione Precedente

[Configurazione del Corso](../00-course-setup/README.md)

## Lezione Successiva

[Esplorare i Framework Agentici](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->