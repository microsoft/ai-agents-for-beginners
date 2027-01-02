# 🛠️ Uso avanzato degli strumenti con Microsoft Foundry (Responses API) (.NET)

## 📋 Obiettivi di apprendimento

Questo notebook illustra modelli di integrazione degli strumenti di livello enterprise usando Microsoft Agent Framework in .NET con Microsoft Foundry (Responses API). Imparerai a creare agenti sofisticati con diversi strumenti specializzati, sfruttando la tipizzazione forte di C#e le funzionalità enterprise di .NET.

### Funzionalità avanzate degli strumenti che imparerai a usare

- 🔧 **Architettura multi-strumento**: Creazione di agenti con diverse funzionalità specializzate
- 🎯 **Esecuzione degli strumenti con sicurezza dei tipi**: Sfruttamento di C#per la convalida in fase di compilazione
- 📊 **Modelli di strumenti enterprise**: Progettazione degli strumenti e gestione degli errori pronti per la produzione
- 🔗 **Composizione degli strumenti**: Combinazione di strumenti per flussi di lavoro aziendali complessi

## 🎯 Vantaggi dell'architettura degli strumenti .NET

### Funzionalità degli strumenti enterprise

- **Convalida in fase di compilazione**: La tipizzazione forte garantisce la correttezza dei parametri degli strumenti
- **Inserimento delle dipendenze**: Integrazione del contenitore IoC per la gestione degli strumenti
- **Modelli/async/await**: Esecuzione degli strumenti non bloccante con una corretta gestione delle risorse
- **Registrazione strutturata**: Integrazione della registrazione incorporata per monitorare l'esecuzione degli strumenti

### Modelli pronti per la produzione

- **Gestione delle eccezioni**: Gestione completa degli errori con eccezioni tipizzate
- **Gestione delle risorse**: Modelli di rilascio appropriati e gestione della memoria
- **Monitoraggio delle prestazioni**: Metriche e contatori delle prestazioni integrati
- **Gestione della configurazione**: Configurazione con sicurezza dei tipi e convalida

## 🔧 Architettura tecnica

### Componenti principali degli strumenti .NET

- **Microsoft.Extensions.AI**: Livello di astrazione unificato per gli strumenti
- **Microsoft.Agents.AI**: Orchestrazione degli strumenti di livello enterprise
- **Microsoft Foundry (Responses API)**: Client API ad alte prestazioni con pool di connessioni

### Pipeline di esecuzione degli strumenti

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Categorie e modelli degli strumenti

### 1. **Strumenti di elaborazione dei dati**

- **Convalida dell'input**: Tipizzazione forte con annotazioni dei dati
- **Operazioni di trasformazione**: Conversione e formattazione dei dati con sicurezza dei tipi
- **Logica aziendale**: Strumenti di calcolo e analisi specifici del dominio
- **Formattazione dell'output**: Generazione di risposte strutturate

### 2. **Strumenti di integrazione** 

- **Connettori API**: Integrazione di servizi RESTful con HttpClient
- **Strumenti per database**: Integrazione di Entity Framework per l'accesso ai dati
- **Operazioni sui file**: Operazioni sicure sul file system con convalida
- **Servizi esterni**: Modelli di integrazione di servizi di terze parti

### 3. **Strumenti di utilità**

- **Elaborazione del testo**: Utilità per la manipolazione e la formattazione delle stringhe
- **Operazioni su date/e orari**: Calcoli di date/e orari sensibili alle impostazioni cultura
- **Strumenti matematici**: Calcoli di precisione e operazioni statistiche
- **Strumenti di convalida**: Convalida delle regole aziendali e verifica dei dati

Vuoi creare agenti di livello enterprise con potenti strumenti con sicurezza dei tipi in .NET? Progettiamo insieme soluzioni professionali! 🏢⚡

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti in-process. Chiamano la Responses API del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati indicano come sperimentali alcuni tipi di Responses e strumenti; gli esempi attivano esplicitamente le diagnostiche corrispondenti.

### Prerequisiti

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o versione successiva
- Un [abbonamento Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di modelli compatibile con Responses
- L' [Interfaccia della riga di comando di Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

### Variabili di ambiente obbligatorie

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Codice di esempio

Per eseguire l'esempio di codice,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Oppure usando la CLI dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consulta [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) per il codice completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->