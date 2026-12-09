# 🌍 Agente di viaggio IA con Microsoft Agent Framework (.NET)

## 📋 Panoramica dello scenario

Questo esempio illustra come creare un agente intelligente per la pianificazione dei viaggi usando Microsoft Agent Framework per .NET. L'agente può generare automaticamente itinerari personalizzati per gite di un giorno in destinazioni casuali in tutto il mondo.

### Funzionalità principali:

- 🎲 **Selezione casuale della destinazione**: usa uno strumento personalizzato per scegliere le mete delle vacanze
- 🗺️ **Pianificazione intelligente del viaggio**: crea itinerari dettagliati giorno per giorno
- 🔄 **Streaming in tempo reale**: supporta risposte sia immediate che in streaming
- 🛠️ **Integrazione di strumenti personalizzati**: illustra come estendere le funzionalità dell'agente

## 🔧 Architettura tecnica

### Tecnologie principali

- **Microsoft Agent Framework**: implementazione .NET più recente per lo sviluppo di agenti IA
- **Microsoft Foundry (Responses API)**: usa la Responses API di Microsoft Foundry per l'inferenza del modello
- **Azure Identity**: accesso sicuro tramite `AzureCliCredential` (`az login`)
- **Configurazione sicura**: gestione degli endpoint basata sull'ambiente

### Componenti principali

1. **AIAgent**: l'orchestratore principale dell'agente, che gestisce il flusso della conversazione
2. **Strumenti personalizzati**: `GetRandomDestination()` funzione disponibile per l'agente
3. **Client Responses**: interfaccia di conversazione basata su Microsoft Foundry Responses
4. **Supporto per lo streaming**: funzionalità di generazione delle risposte in tempo reale

### Modello di integrazione

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti nel processo. Chiamano l'API Responses del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. Alcuni tipi di Responses e di strumenti nei pacchetti SDK fissati sono contrassegnati come sperimentali; gli esempi attivano esplicitamente le relative diagnostiche.

### Prerequisiti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o versione successiva
- Una [sottoscrizione Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di modelli compatibile con Responses
- L'[Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Oppure usando la CLI dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consulta [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) per il codice completo.

## 🎓 Punti chiave

1. **Architettura degli agenti**: Microsoft Agent Framework offre un approccio chiaro e sicuro rispetto ai tipi per creare agenti IA in .NET
2. **Integrazione degli strumenti**: le funzioni decorate con gli attributi `[Description]` diventano strumenti disponibili per l'agente
3. **Gestione della configurazione**: le variabili di ambiente e la gestione sicura delle credenziali seguono le procedure consigliate per .NET
4. **Microsoft Foundry Responses API**: l'agente usa Microsoft Foundry Responses API tramite Azure.AI.Projects SDK

## 🔗 Risorse aggiuntive

- [Documentazione di Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK di Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [App .NET a file singolo](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->