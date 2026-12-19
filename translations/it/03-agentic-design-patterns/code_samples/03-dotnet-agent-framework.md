# 🎨 Modelli di progettazione agentica con Microsoft Foundry (Responses API) (.NET)

## 📋 Obiettivi di apprendimento

Questo esempio illustra modelli di progettazione di livello aziendale per creare agenti intelligenti usando Microsoft Agent Framework in .NET con Microsoft Foundry (Responses API) . Imparerai modelli professionali e approcci architetturali che rendono gli agenti pronti per la produzione, manutenibili e scalabili.

### Modelli di progettazione aziendale

- 🏭 **Factory Pattern**: Creazione standardizzata di agenti con l'iniezione delle dipendenze
- 🔧 **Builder Pattern**: Configurazione e impostazione fluide degli agenti
- 🧵 **Modelli thread-safe**: Gestione simultanea delle conversazioni
- 📋 **Repository Pattern**: Gestione organizzata di strumenti e funzionalità

## 🎯 Vantaggi architetturali specifici di .NET

### Funzionalità aziendali

- **Tipizzazione forte**: Convalida in fase di compilazione e supporto di IntelliSense
- **Iniezione delle dipendenze**: Integrazione con il contenitore DI integrato
- **Gestione della configurazione**: Modelli IConfiguration e Options
- **Async/Await**: Supporto nativo per la programmazione asincrona

### Modelli pronti per la produzione

- **Integrazione della registrazione**: Supporto per ILogger e la registrazione strutturata
- **Controlli di integrità**: Monitoraggio e diagnostica integrati
- **Convalida della configurazione**: Tipizzazione forte con annotazioni dei dati
- **Gestione degli errori**: Gestione strutturata delle eccezioni

## 🔧 Architettura tecnica

### Componenti principali di .NET

- **Microsoft.Extensions.AI**: Astrazioni unificate per i servizi di IA
- **Microsoft.Agents.AI**: Framework aziendale per l'orchestrazione degli agenti
- **Microsoft Foundry (Responses API)**: Modelli di client API a prestazioni elevate
- **Sistema di configurazione**: Integrazione con appsettings.json e l'ambiente

### Implementazione dei modelli di progettazione

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Modelli aziendali illustrati

### 1. **Modelli creazionali**

- **Factory degli agenti**: Creazione centralizzata degli agenti con configurazione coerente
- **Builder Pattern**: API fluida per configurazioni complesse degli agenti
- **Singleton Pattern**: Risorse condivise e gestione della configurazione
- **Iniezione delle dipendenze**: Accoppiamento debole e testabilità

### 2. **Modelli comportamentali**

- **Strategy Pattern**: Strategie intercambiabili per l'esecuzione degli strumenti
- **Command Pattern**: Operazioni degli agenti incapsulate con annullamento/ripristino
- **Observer Pattern**: Gestione del ciclo di vita degli agenti basata sugli eventi
- **Template Method**: Flussi di lavoro standardizzati per l'esecuzione degli agenti

### 3. **Modelli strutturali**

- **Adapter Pattern**: Microsoft Foundry (Responses API) livello di integrazione
- **Decorator Pattern**: Potenziamento delle funzionalità degli agenti
- **Facade Pattern**: Interfacce semplificate per l'interazione con gli agenti
- **Proxy Pattern**: Caricamento differito e memorizzazione nella cache per migliorare le prestazioni

## 📚 Principi di progettazione .NET

### Principi SOLID

- **Responsabilità singola**: Ogni componente ha uno scopo ben definito
- **Aperto/Chiuso**: Estensibile senza modifiche
- **Sostituzione di Liskov**: Implementazioni di strumenti basate su interfacce
- **Segregazione delle interfacce**: Interfacce mirate e coese
- **Inversione delle dipendenze**: Dipendere dalle astrazioni, non dalle implementazioni concrete

### Architettura pulita

- **Livello di dominio**: Astrazioni fondamentali per agenti e strumenti
- **Livello applicativo**: Orchestrazione degli agenti e flussi di lavoro
- **Livello infrastrutturale**: Microsoft Foundry (Responses API) integrazione e servizi esterni
- **Livello di presentazione**: Interazione con l'utente e formattazione delle risposte

## 🔒 Considerazioni aziendali

### Sicurezza

- **Gestione delle credenziali**: Gestione sicura delle chiavi API con IConfiguration
- **Convalida dell'input**: Tipizzazione forte e convalida delle annotazioni dei dati
- **Sanificazione dell'output**: Elaborazione e filtraggio sicuri delle risposte
- **Registrazione di audit**: Tracciamento completo delle operazioni

### Prestazioni

- **Modelli asincroni**: Operazioni I/O non bloccanti
- **Pooling delle connessioni**: Gestione efficiente dei client HTTP
- **Memorizzazione nella cache**: Memorizzazione nella cache delle risposte per prestazioni migliori
- **Gestione delle risorse**: Modelli corretti di rilascio e pulizia

### Scalabilità

- **Thread safety**: Supporto per l'esecuzione simultanea degli agenti
- **Pooling delle risorse**: Utilizzo efficiente delle risorse
- **Gestione del carico**: Limitazione della frequenza e gestione della contropressione
- **Monitoraggio**: Metriche delle prestazioni e controlli di integrità

## 🚀 Distribuzione in produzione

- **Gestione della configurazione**: Impostazioni specifiche per l'ambiente
- **Strategia di registrazione**: Registrazione strutturata con ID di correlazione
- **Gestione degli errori**: Gestione globale delle eccezioni con ripristino appropriato
- **Monitoraggio**: Application Insights e contatori delle prestazioni
- **Test**: Modelli per test unitari, test di integrazione e test di carico

Pronto a creare agenti intelligenti di livello aziendale con .NET? Progettiamo un'architettura solida! 🏢✨

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti in-process. Chiamano la Responses API del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK fissati a una versione specifica contrassegnano alcuni tipi Responses e degli strumenti come sperimentali; gli esempi acconsentono esplicitamente a tali diagnostiche.

### Prerequisiti

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o versione successiva
- Un [abbonamento Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di modello compatibile con Responses
- L' [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Oppure usando la CLI di dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Vedi [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) per il codice completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->