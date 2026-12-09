# 🎨 Pattern di progettazione agentica con Microsoft Foundry (Responses API) (.NET)

## 📋 Obiettivi di apprendimento

Questo esempio illustra pattern di progettazione di livello aziendale per creare agenti intelligenti usando Microsoft Agent Framework in .NET con l’integrazione di Microsoft Foundry (Responses API). Imparerai pattern professionali e approcci architetturali che rendono gli agenti pronti per la produzione, manutenibili e scalabili.

### Pattern di progettazione aziendali

- 🏭 **Pattern Factory**: Creazione standardizzata di agenti con inserimento delle dipendenze
- 🔧 **Pattern Builder**: Configurazione e impostazione fluide degli agenti
- 🧵 **Pattern thread-safe**: Gestione simultanea delle conversazioni
- 📋 **Pattern Repository**: Gestione organizzata di strumenti e funzionalità

## 🎯 Vantaggi architetturali specifici di .NET

### Funzionalità aziendali

- **Tipizzazione forte**: Convalida in fase di compilazione e supporto IntelliSense
- **Inserimento delle dipendenze**: Integrazione con il contenitore DI integrato
- **Gestione della configurazione**: Pattern IConfiguration e Options
- **Async/Await**: Supporto nativo per la programmazione asincrona

### Pattern pronti per la produzione

- **Integrazione della registrazione**: Supporto per ILogger e la registrazione strutturata
- **Controlli di integrità**: Monitoraggio e diagnostica integrati
- **Convalida della configurazione**: Tipizzazione forte con annotazioni dei dati
- **Gestione degli errori**: Gestione strutturata delle eccezioni

## 🔧 Architettura tecnica

### Componenti principali di .NET

- **Microsoft.Extensions.AI**: Astrazioni unificate per i servizi IA
- **Microsoft.Agents.AI**: Framework di orchestrazione degli agenti per le aziende
- **Microsoft Foundry (Responses API)**: Pattern di client API ad alte prestazioni
- **Sistema di configurazione**: appsettings.json e integrazione con l'ambiente

### Implementazione dei pattern di progettazione

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Pattern aziendali illustrati

### 1. **Pattern creazionali**

- **Factory degli agenti**: Creazione centralizzata di agenti con configurazione coerente
- **Pattern Builder**: API fluida per configurazioni complesse degli agenti
- **Pattern Singleton**: Risorse condivise e gestione della configurazione
- **Inserimento delle dipendenze**: Accoppiamento debole e testabilità

### 2. **Pattern comportamentali**

- **Pattern Strategy**: Strategie intercambiabili di esecuzione degli strumenti
- **Pattern Command**: Operazioni degli agenti incapsulate con annullamento/ripristino
- **Pattern Observer**: Gestione del ciclo di vita degli agenti basata su eventi
- **Template Method**: Flussi di esecuzione degli agenti standardizzati

### 3. **Pattern strutturali**

- **Pattern Adapter**: Livello di integrazione di Microsoft Foundry (Responses API)
- **Pattern Decorator**: Potenziamento delle funzionalità degli agenti
- **Pattern Facade**: Interfacce semplificate per l'interazione con gli agenti
- **Pattern Proxy**: Caricamento differito e memorizzazione nella cache per migliorare le prestazioni

## 📚 Principi di progettazione .NET

### Principi SOLID

- **Responsabilità singola**: Ogni componente ha uno scopo ben definito
- **Aperto/Chiuso**: Estensibile senza modifiche
- **Sostituzione di Liskov**: Implementazioni degli strumenti basate su interfacce
- **Segregazione delle interfacce**: Interfacce mirate e coese
- **Inversione delle dipendenze**: Dipendere dalle astrazioni, non dalle implementazioni concrete

### Architettura pulita

- **Livello di dominio**: Astrazioni fondamentali di agenti e strumenti
- **Livello applicativo**: Orchestrazione e flussi di lavoro degli agenti
- **Livello infrastrutturale**: Integrazione di Microsoft Foundry (Responses API) e servizi esterni
- **Livello di presentazione**: Interazione con l'utente e formattazione delle risposte

## 🔒 Considerazioni aziendali

### Sicurezza

- **Gestione delle credenziali**: Gestione sicura delle chiavi API con IConfiguration
- **Convalida degli input**: Tipizzazione forte e convalida delle annotazioni dei dati
- **Sanificazione dell'output**: Elaborazione e filtraggio sicuri delle risposte
- **Registrazione di audit**: Tracciamento completo delle operazioni

### Prestazioni

- **Pattern asincroni**: Operazioni di I/O non bloccanti
- **Pooling delle connessioni**: Gestione efficiente del client HTTP
- **Memorizzazione nella cache**: Memorizzazione delle risposte nella cache per prestazioni migliori
- **Gestione delle risorse**: Pattern corretti di rilascio e pulizia

### Scalabilità

- **Sicurezza dei thread**: Supporto per l'esecuzione simultanea degli agenti
- **Pooling delle risorse**: Utilizzo efficiente delle risorse
- **Gestione del carico**: Limitazione della frequenza e gestione della contropressione
- **Monitoraggio**: Metriche delle prestazioni e controlli di integrità

## 🚀 Distribuzione in produzione

- **Gestione della configurazione**: Impostazioni specifiche per ambiente
- **Strategia di registrazione**: Registrazione strutturata con ID di correlazione
- **Gestione degli errori**: Gestione globale delle eccezioni con ripristino appropriato
- **Monitoraggio**: Application Insights e contatori delle prestazioni
- **Test**: Test unitari, test di integrazione e pattern di test di carico

Pronto a creare agenti intelligenti di livello aziendale con .NET? Progettiamo qualcosa di robusto! 🏢✨

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti nel processo. Chiamano l'API Responses del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati contrassegnano alcuni tipi Responses e di strumenti come sperimentali; gli esempi acconsentono esplicitamente a tali diagnostiche.

### Prerequisiti

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o versione successiva
- Una [sottoscrizione Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di modelli compatibile con Responses
- L'[interfaccia a riga di comando di Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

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

Oppure usando la CLI dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Vedi [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) per il codice completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->