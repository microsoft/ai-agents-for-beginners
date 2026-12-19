# 🔍 RAG aziendale con Microsoft Foundry (.NET)

## 📋 Obiettivi di apprendimento

Usa Microsoft Agent Framework e un agente Microsoft Foundry versionato per rispondere a una domanda sull’assicurazione di viaggio a partire dal documento fornito `document.md`.

- Carica il documento e attendi che termini l’indicizzazione in un archivio vettoriale.
- Assegna all’agente uno strumento File Search circoscritto a tale archivio.
- Richiedi una risposta con citazioni. Prova a porre una domanda non pertinente per verificare se l’agente segue l’istruzione di rifiutare la richiesta.
- Al termine dell’esercizio, rimuovi il file caricato, l’archivio e la versione dell’agente.

## 🎯 Architettura RAG aziendale

### Componenti aziendali fondamentali
- **Microsoft Foundry**: Piattaforma IA aziendale gestita con funzionalità di sicurezza e conformità
- **Agenti con controllo delle versioni**: Una definizione dichiarativa di agente Foundry associa File Search all’archivio vettoriale usato in questa esecuzione
- **Gestione degli archivi vettoriali**: Indicizzazione e recupero di documenti di livello aziendale
- **Integrazione dell’identità**: Autenticazione Microsoft Entra ID e controllo degli accessi basato sui ruoli

### Vantaggi aziendali di .NET
- **Sicurezza dei tipi**: Convalida in fase di compilazione per le operazioni RAG e le strutture dati
- **Prestazioni asincrone**: Elaborazione dei documenti e operazioni di ricerca non bloccanti
- **Gestione della memoria**: Utilizzo efficiente delle risorse per raccolte di documenti di grandi dimensioni
- **Modelli di integrazione**: Integrazione nativa dei servizi Azure con l’inserimento delle dipendenze

## 🏗️ Architettura tecnica

### Pipeline RAG aziendale
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componenti fondamentali di .NET
- **Azure.AI.Projects**: Crea un agente con controllo delle versioni e ottieni client per file, archivi vettoriali e Responses con ambito di progetto.
- **Azure.Identity**: Usa `AzureCliCredential` dopo `az login`.
- **Microsoft Agent Framework**: Adatta il client Responses associato alla versione a un `AIAgent` e poni la domanda in un `AgentSession`.

## 🔧 Funzionalità e vantaggi aziendali

Le sezioni relative a sicurezza, scalabilità e distribuzione descrivono aspetti da considerare per estendere questo esempio, non controlli implementati dalla demo.

### Sicurezza e conformità
- **Integrazione con Microsoft Entra ID**: Gestione e autenticazione delle identità aziendali
- **Accesso basato sui ruoli**: Autorizzazioni granulari per l’accesso ai documenti e le operazioni
- **Protezione dei dati**: Crittografia dei documenti sensibili a riposo e in transito
- **Registrazione di audit**: Tracciamento completo delle attività per soddisfare i requisiti di conformità

### Prestazioni e scalabilità
- **Pooling delle connessioni**: Gestione efficiente delle connessioni ai servizi Azure
- **Elaborazione asincrona**: Operazioni non bloccanti per scenari ad alto throughput
- **Strategie di memorizzazione nella cache**: Memorizzazione intelligente nella cache dei documenti consultati di frequente
- **Bilanciamento del carico**: Elaborazione distribuita per distribuzioni su larga scala

### Gestione e monitoraggio
- **Controlli di integrità**: Monitoraggio integrato dei componenti del sistema RAG
- **Metriche delle prestazioni**: Analisi dettagliate sulla qualità della ricerca e sui tempi di risposta
- **Gestione degli errori**: Gestione completa delle eccezioni con criteri di nuovo tentativo
- **Gestione della configurazione**: Impostazioni specifiche dell’ambiente con convalida

## ⚙️ Prerequisiti e configurazione

Esegui dalla cartella `05-agentic-rag/code_samples` in modo che `document.md` si risolva. Usa un kernel C# (.NET Interactive) per il notebook. I pacchetti SDK bloccati a versioni specifiche contrassegnano come sperimentali alcuni tipi Responses e degli strumenti; gli esempi accettano esplicitamente gli avvisi relativi a queste diagnostiche.

**Ambiente di sviluppo:**
- .NET 10 SDK o versione successiva
- Visual Studio con supporto per .NET 10 oppure VS Code con l’estensione C# #
- Sottoscrizione Azure con accesso a Microsoft Foundry

**Pacchetti NuGet richiesti:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ambiente e autorizzazioni:** Accedi con `az login`. La tua identità deve disporre del ruolo **Foundry User** nel progetto per creare la versione dell’agente e usare File Search. Segui le istruzioni in [Configurazione del corso](../../00-course-setup/README.md) per verificare l’accesso al progetto. Imposta queste variabili della shell oppure inseriscile in un file non tracciato `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

La distribuzione deve supportare Responses e File Search. L’app carica solo il `document.md`fornito, attende l’indicizzazione, quindi invia query alla versione che ha creato. Tenta di eliminare tale versione, l’archivio vettoriale e il file caricato in `finally`. Se l’esecuzione viene interrotta, controlla che non siano rimasti elementi nel progetto.

## 📊 Modelli RAG aziendali

### Modelli di gestione dei documenti
- **Caricamento in blocco**: Elaborazione efficiente di raccolte di documenti di grandi dimensioni
- **Aggiornamenti incrementali**: Aggiunta e modifica di documenti in tempo reale
- **Controllo delle versioni**: Controllo delle versioni dei documenti e tracciamento delle modifiche
- **Gestione dei metadati**: Attributi e tassonomie dettagliati dei documenti

### Modelli di ricerca e recupero
- **Ricerca ibrida**: Combinazione di ricerca semantica e per parole chiave per ottenere risultati ottimali
- **Ricerca sfaccettata**: Filtraggio e categorizzazione multidimensionali
- **Ottimizzazione della pertinenza**: Algoritmi di scoring personalizzati per esigenze specifiche del dominio
- **Ordinamento dei risultati**: Ordinamento avanzato con integrazione della logica aziendale

### Modelli di sicurezza
- **Sicurezza a livello di documento**: Controllo granulare degli accessi per ciascun documento
- **Classificazione dei dati**: Etichettatura automatica della sensibilità e protezione
- **Registri di audit**: Registrazione completa di tutte le operazioni RAG
- **Protezione della privacy**: Funzionalità di rilevamento e oscuramento dei dati personali (PII)

## 🔒 Funzionalità di sicurezza aziendale

### Autenticazione e autorizzazione
`AIProjectClient` usa la tua identità di Azure CLI. Le assegnazioni dei ruoli di progetto, non le istruzioni nel prompt, determinano chi può creare agenti o leggere i file caricati.

### Protezione dei dati
- **Crittografia**: Crittografia end-to-end di documenti e indici di ricerca
- **Controlli di accesso**: Integrazione con Microsoft Entra ID per le autorizzazioni di utenti e gruppi
- **Residenza dei dati**: Controlli geografici sulla posizione dei dati per garantire la conformità
- **Backup e ripristino**: Funzionalità automatizzate di backup e ripristino di emergenza

## 📈 Ottimizzazione delle prestazioni

### Modelli di elaborazione asincrona
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gestione della memoria
- **Elaborazione in streaming**: Gestisci documenti di grandi dimensioni senza problemi di memoria
- **Pooling delle risorse**: Riutilizzo efficiente delle risorse costose
- **Garbage collection**: Modelli ottimizzati di allocazione della memoria
- **Gestione delle connessioni**: Gestione corretta del ciclo di vita delle connessioni ai servizi Azure

### Strategie di memorizzazione nella cache
- **Memorizzazione nella cache delle query**: Memorizza nella cache le ricerche eseguite di frequente
- **Memorizzazione nella cache dei documenti**: Memorizzazione in memoria dei documenti più consultati
- **Memorizzazione nella cache degli indici**: Memorizzazione nella cache ottimizzata degli indici vettoriali
- **Memorizzazione nella cache dei risultati**: Memorizzazione intelligente nella cache delle risposte generate

## 📊 Casi d’uso aziendali

### Gestione delle conoscenze
- **Wiki aziendale**: Ricerca intelligente nelle basi di conoscenza aziendali
- **Normative e procedure**: Indicazioni automatizzate su conformità e procedure
- **Materiali di formazione**: Assistenza intelligente per l’apprendimento e lo sviluppo
- **Banche dati di ricerca**: Sistemi di analisi di articoli accademici e di ricerca

### Assistenza clienti
- **Base di conoscenza per l’assistenza**: Risposte automatizzate per il servizio clienti
- **Documentazione del prodotto**: Recupero intelligente delle informazioni sui prodotti
- **Guide alla risoluzione dei problemi**: Assistenza contestuale alla risoluzione dei problemi
- **Sistemi di domande frequenti**: Generazione dinamica di domande frequenti a partire da raccolte di documenti

### Conformità normativa
- **Analisi dei documenti legali**: Analisi intelligente di contratti e documenti legali
- **Monitoraggio della conformità**: Verifica automatizzata della conformità normativa
- **Valutazione dei rischi**: Analisi e reportistica dei rischi basate sui documenti
- **Supporto per gli audit**: Ricerca intelligente di documenti per gli audit

## 🚀 Distribuzione in produzione

### Monitoraggio e osservabilità
- **Application Insights**: Telemetria dettagliata e monitoraggio delle prestazioni
- **Metriche personalizzate**: Monitoraggio e avvisi per KPI specifici dell’azienda
- **Tracciamento distribuito**: Tracciamento end-to-end delle richieste attraverso i servizi
- **Dashboard di integrità**: Visualizzazione in tempo reale dell’integrità e delle prestazioni del sistema

### Scalabilità e affidabilità
- **Scalabilità automatica**: Scalabilità automatica in base al carico e alle metriche delle prestazioni
- **Alta disponibilità**: Distribuzione multiregionale con funzionalità di failover
- **Test di carico**: Convalida delle prestazioni in condizioni di carico aziendale
- **Ripristino di emergenza**: Procedure automatizzate di backup e ripristino

Pronto a creare sistemi RAG di livello aziendale in grado di gestire documenti sensibili su larga scala? Progettiamo sistemi intelligenti di gestione delle conoscenze per le aziende! 🏢📖✨

## Implementazione del codice

[Edizione per notebook](./05-dotnet-agent-framework.ipynb) · [App basata su file](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Per eseguire l’esempio:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Oppure usa `dotnet run` direttamente:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Il codice illustra:

1. **Installazione dei pacchetti**: Installazione dei pacchetti NuGet richiesti per Azure AI Agents
2. **Configurazione dell’ambiente**: Caricamento dell’endpoint di Microsoft Foundry e delle impostazioni del modello
3. **Caricamento del documento**: Caricamento di un documento per l’elaborazione RAG
4. **Creazione dell’archivio vettoriale**: Creazione di un archivio vettoriale per la ricerca semantica
5. **Configurazione dell’agente**: Configurazione di un agente IA con funzionalità di ricerca nei file
6. **Esecuzione delle query**: Esecuzione di query sul documento caricato

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->