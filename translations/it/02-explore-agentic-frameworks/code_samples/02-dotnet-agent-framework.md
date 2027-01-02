# 🔍 Esplorazione di Microsoft Agent Framework - Agente di base (.NET)

## 📋 Obiettivi di apprendimento

Questo esempio esplora i concetti fondamentali di Microsoft Agent Framework tramite l'implementazione di un agente di base in .NET. Imparerai i principali pattern agentici e capirai come funzionano gli agenti intelligenti dietro le quinte usando C# e l'ecosistema .NET.

### Cosa scoprirai

- 🏗️ **Architettura degli agenti**: Comprendere la struttura di base degli agenti IA in .NET
- 🛠️ **Integrazione degli strumenti**: Come gli agenti usano funzioni esterne per ampliare le proprie capacità  
- 💬 **Flusso della conversazione**: Gestione delle conversazioni su più turni e del contesto tramite la gestione delle sessioni
- 🔧 **Pattern di configurazione**: Procedure consigliate per la configurazione e la gestione degli agenti in .NET

## 🎯 Concetti chiave trattati

### Principi dei framework agentici

- **Autonomia**: Come gli agenti prendono decisioni autonome usando le astrazioni di IA di .NET
- **Reattività**: Rispondere ai cambiamenti ambientali e agli input degli utenti
- **Proattività**: Prendere l'iniziativa in base agli obiettivi e al contesto
- **Abilità sociali**: Interagire tramite il linguaggio naturale con le sessioni dell'agente

### Componenti tecnici

- **AIAgent**: Orchestrazione principale dell'agente e gestione delle conversazioni (.NET)
- **Funzioni degli strumenti**: Estensione delle funzionalità dell'agente con C# metodi e attributi
- **Integrazione con Microsoft Foundry**: Sfruttare i modelli linguistici tramite l'API Responses di Microsoft Foundry
- **Configurazione sicura**: Gestione degli endpoint basata sull'ambiente

## 🔧 Stack tecnologico

### Tecnologie principali

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API Responses) integrazione
- Pattern d'uso del client Azure.AI.Projects
- Configurazione basata sull'ambiente del processo

### Funzionalità dell'agente

- Comprensione e generazione del linguaggio naturale
- Chiamata di funzioni e uso degli strumenti con C# attributi
- Risposte consapevoli del contesto con le sessioni di conversazione
- Architettura estensibile con pattern di dependency injection

## 📚 Confronto tra framework

Questo esempio illustra l'approccio di Microsoft Agent Framework rispetto ad altri framework agentici:

| Funzionalità | Microsoft Agent Framework | Altri framework |
|---------|-------------------------|------------------|
| **Integrazione** | Ecosistema Microsoft nativo | Compatibilità variabile |
| **Semplicità** | API pulita e intuitiva | Configurazione spesso complessa |
| **Estensibilità** | Facile integrazione degli strumenti | Dipende dal framework |
| **Pronto per le aziende** | Progettato per la produzione | Varia a seconda del framework |

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti nel processo. Chiamano l'API Responses del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati su versioni specifiche contrassegnano alcuni tipi Responses e degli strumenti come sperimentali; gli esempi acconsentono esplicitamente a questi avvisi diagnostici.

### Prerequisiti

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o versione successiva
- Un [abbonamento Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di un modello compatibile con Responses
- L' [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Oppure usando la CLI dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consulta [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) per il codice completo.

## 🎓 Concetti chiave

1. **Architettura degli agenti**: Microsoft Agent Framework offre un approccio pulito e sicuro rispetto ai tipi per creare agenti IA in .NET
2. **Integrazione degli strumenti**: Le funzioni decorate con `[Description]` attributi diventano strumenti disponibili per l'agente
3. **Contesto della conversazione**: La gestione delle sessioni consente conversazioni su più turni con piena consapevolezza del contesto
4. **Gestione della configurazione**: Le variabili di ambiente e la gestione sicura delle credenziali seguono le procedure consigliate di .NET
5. **API Responses di Microsoft Foundry**: L'agente usa l'API Responses di Microsoft Foundry tramite Azure.AI.Projects SDK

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