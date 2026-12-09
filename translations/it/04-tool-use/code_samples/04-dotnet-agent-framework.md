# 🛠️ Uso avanzato degli strumenti con Microsoft Foundry (Responses API) (.NET)

## 📋 Obiettivi di apprendimento

Questo notebook illustra modelli di integrazione degli strumenti di livello aziendale usando Microsoft Agent Framework in .NET con Microsoft Foundry (Responses API). Imparerai a creare agenti sofisticati con più strumenti specializzati, sfruttando la tipizzazione forte di C# e le funzionalità aziendali di .NET.

### Funzionalità avanzate degli strumenti che padroneggerai

- 🔧 **Architettura multi-strumento**: creazione di agenti con più funzionalità specializzate
- 🎯 **Esecuzione degli strumenti con sicurezza dei tipi**: sfruttare la convalida in fase di compilazione di C#
- 📊 **Modelli di strumenti aziendali**: progettazione degli strumenti e gestione degli errori pronte per la produzione
- 🔗 **Composizione degli strumenti**: combinazione di strumenti per flussi di lavoro aziendali complessi

## 🎯 Vantaggi dell'architettura degli strumenti in .NET

### Funzionalità aziendali degli strumenti

- **Convalida in fase di compilazione**: la tipizzazione forte garantisce la correttezza dei parametri degli strumenti
- **Inserimento delle dipendenze**: integrazione del contenitore IoC per la gestione degli strumenti
- **Modelli Async/Await**: esecuzione degli strumenti non bloccante con una corretta gestione delle risorse
- **Registrazione strutturata**: integrazione della registrazione incorporata per monitorare l'esecuzione degli strumenti

### Modelli pronti per la produzione

- **Gestione delle eccezioni**: gestione completa degli errori con eccezioni tipizzate
- **Gestione delle risorse**: modelli di rilascio corretti e gestione della memoria
- **Monitoraggio delle prestazioni**: metriche e contatori delle prestazioni incorporati
- **Gestione della configurazione**: configurazione con sicurezza dei tipi e convalida

## 🔧 Architettura tecnica

### Componenti principali degli strumenti .NET

- **Microsoft.Extensions.AI**: livello di astrazione unificato degli strumenti
- **Microsoft.Agents.AI**: orchestrazione degli strumenti di livello aziendale
- **Microsoft Foundry (Responses API)**: client API ad alte prestazioni con pooling delle connessioni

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

- **Convalida dell'input**: tipizzazione forte con annotazioni dei dati
- **Operazioni di trasformazione**: conversione e formattazione dei dati con sicurezza dei tipi
- **Logica aziendale**: strumenti di calcolo e analisi specifici del dominio
- **Formattazione dell'output**: generazione di risposte strutturate

### 2. **Strumenti di integrazione** 

- **Connettori API**: integrazione di servizi RESTful con HttpClient
- **Strumenti per database**: integrazione di Entity Framework per l'accesso ai dati
- **Operazioni sui file**: operazioni sicure sul file system con convalida
- **Servizi esterni**: modelli di integrazione di servizi di terze parti

### 3. **Strumenti di utilità**

- **Elaborazione del testo**: utilità per la manipolazione e la formattazione delle stringhe
- **Operazioni su data/ora**: calcoli di data/ora consapevoli delle impostazioni cultura
- **Strumenti matematici**: calcoli di precisione e operazioni statistiche
- **Strumenti di convalida**: convalida delle regole aziendali e verifica dei dati

Pronto a creare agenti di livello aziendale con funzionalità degli strumenti potenti e con sicurezza dei tipi in .NET? Progettiamo alcune soluzioni di livello professionale! 🏢⚡

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti in-process. Chiamano l'API Responses del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati contrassegnano alcuni tipi di Responses e degli strumenti come sperimentali; gli esempi accettano esplicitamente tali diagnostiche.

### Prerequisiti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o superiore
- Una [sottoscrizione Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di modello compatibile con Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

### Variabili di ambiente richieste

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