# 🌍 Agente di viaggio IA con Microsoft Agent Framework (.NET)

## 📋 Panoramica dello scenario

Questo esempio mostra come creare un agente intelligente per la pianificazione dei viaggi usando Microsoft Agent Framework per .NET. L'agente può generare automaticamente itinerari personalizzati per gite di un giorno in destinazioni casuali in tutto il mondo.

### Funzionalità principali:

- 🎲 **Selezione casuale della destinazione**: Usa uno strumento personalizzato per scegliere le mete di vacanza
- 🗺️ **Pianificazione intelligente del viaggio**: Crea itinerari dettagliati giorno per giorno
- 🔄 **Streaming in tempo reale**: Supporta sia le risposte immediate sia quelle in streaming
- 🛠️ **Integrazione di strumenti personalizzati**: Mostra come estendere le funzionalità dell'agente

## 🔧 Architettura tecnica

### Tecnologie principali

- **Microsoft Agent Framework**: La più recente implementazione .NET per lo sviluppo di agenti IA
- **Microsoft Foundry (Responses API)**: Usa Microsoft Foundry Responses API per l'inferenza del modello
- **Azure Identity**: Accesso sicuro tramite `AzureCliCredential` (`az login`)
- **Configurazione sicura**: Gestione degli endpoint basata sull'ambiente

### Componenti principali

1. **AIAgent**: L'orchestratore principale dell'agente, che gestisce il flusso della conversazione
2. **Strumenti personalizzati**: `GetRandomDestination()` function disponibile per l'agente
3. **Client Responses**: Interfaccia di conversazione basata su Microsoft Foundry Responses
4. **Supporto dello streaming**: Funzionalità di generazione delle risposte in tempo reale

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

Gli agenti di questo esempio vengono eseguiti all'interno del processo. Chiamano la Responses API del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati a una versione specifica contrassegnano alcuni tipi Responses e di strumenti come sperimentali; gli esempi acconsentono esplicitamente alla visualizzazione di questi avvisi diagnostici.

### Prerequisiti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o versioni successive
- Un [abbonamento Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di modello compatibile con Responses
- Usa [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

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

Oppure usando la CLI di dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consulta [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) per il codice completo.

## 🎓 Punti chiave

1. **Architettura dell'agente**: Microsoft Agent Framework offre un approccio chiaro e sicuro dal punto di vista dei tipi per creare agenti IA in .NET
2. **Integrazione degli strumenti**: Le funzioni decorate con `[Description]` attributi diventano strumenti disponibili per l'agente
3. **Gestione della configurazione**: Le variabili di ambiente e la gestione sicura delle credenziali seguono le procedure consigliate per .NET
4. **Microsoft Foundry Responses API**: L'agente usa Microsoft Foundry Responses API tramite Azure.AI.Projects SDK

## 🔗 Risorse aggiuntive

- [Documentazione di Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK di Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->