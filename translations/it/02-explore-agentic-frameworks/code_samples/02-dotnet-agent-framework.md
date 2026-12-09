# 🔍 Esplorazione di Microsoft Agent Framework - Agente di base (.NET)

## 📋 Obiettivi di apprendimento

Questo esempio esplora i concetti fondamentali di Microsoft Agent Framework attraverso un'implementazione di base di un agente in .NET. Imparerai i principali pattern agentici e capirai come funzionano gli agenti intelligenti dietro le quinte usando C# e l'ecosistema .NET.

### Cosa scoprirai

- 🏗️ **Architettura degli agenti**: comprendere la struttura di base degli agenti IA in .NET
- 🛠️ **Integrazione degli strumenti**: come gli agenti usano funzioni esterne per estendere le proprie capacità  
- 💬 **Flusso della conversazione**: gestire conversazioni a più turni e il contesto con la gestione delle sessioni
- 🔧 **Pattern di configurazione**: best practice per la configurazione e la gestione degli agenti in .NET

## 🎯 Concetti chiave trattati

### Principi dei framework agentici

- **Autonomia**: come gli agenti prendono decisioni indipendenti usando le astrazioni IA di .NET
- **Reattività**: rispondere ai cambiamenti ambientali e agli input degli utenti
- **Proattività**: prendere l'iniziativa in base agli obiettivi e al contesto
- **Capacità sociale**: interagire tramite il linguaggio naturale con le sessioni degli agenti

### Componenti tecnici

- **AIAgent**: orchestrazione degli agenti e gestione delle conversazioni di base (.NET)
- **Funzioni degli strumenti**: estendere le capacità degli agenti con metodi e attributi C#
- **Integrazione con Microsoft Foundry**: sfruttare i modelli linguistici tramite l'API Responses di Microsoft Foundry
- **Configurazione sicura**: gestione degli endpoint basata sull'ambiente

## 🔧 Stack tecnologico

### Tecnologie principali

- Microsoft Agent Framework (.NET)
- Integrazione con Microsoft Foundry (API Responses)
- Pattern del client Azure.AI.Projects
- Configurazione basata sull'ambiente del processo

### Capacità degli agenti

- Comprensione e generazione del linguaggio naturale
- Chiamata di funzioni e uso di strumenti con attributi C#
- Risposte sensibili al contesto con sessioni di conversazione
- Architettura estensibile con pattern di injection delle dipendenze

## 📚 Confronto tra framework

Questo esempio illustra l'approccio di Microsoft Agent Framework rispetto ad altri framework agentici:

| Funzionalità | Microsoft Agent Framework | Altri framework |
|---------|-------------------------|------------------|
| **Integrazione** | Ecosistema Microsoft nativo | Compatibilità variabile |
| **Semplicità** | API chiara e intuitiva | Spesso configurazione complessa |
| **Estensibilità** | Facile integrazione degli strumenti | Dipende dal framework |
| **Pronto per l'uso aziendale** | Progettato per la produzione | Varia in base al framework |

## 🚀 Per iniziare

Gli agenti di questo esempio vengono eseguiti all'interno del processo. Chiamano l'API Responses del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati contrassegnano alcuni tipi Responses e degli strumenti come sperimentali; gli esempi scelgono esplicitamente di abilitare tali diagnostiche.

### Prerequisiti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o versione successiva
- Una [sottoscrizione Azure](https://azure.microsoft.com/free/) con un progetto Microsoft Foundry e una distribuzione di un modello compatibile con Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — accedi con `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Oppure usando la CLI dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consulta [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) per il codice completo.

## 🎓 Punti chiave

1. **Architettura degli agenti**: Microsoft Agent Framework offre un approccio chiaro e sicuro rispetto ai tipi per creare agenti IA in .NET
2. **Integrazione degli strumenti**: le funzioni decorate con attributi `[Description]` diventano strumenti disponibili per l'agente
3. **Contesto della conversazione**: la gestione delle sessioni consente conversazioni a più turni con piena consapevolezza del contesto
4. **Gestione della configurazione**: le variabili di ambiente e la gestione sicura delle credenziali seguono le best practice di .NET
5. **API Responses di Microsoft Foundry**: l'agente usa l'API Responses di Microsoft Foundry tramite l'SDK Azure.AI.Projects

## 🔗 Risorse aggiuntive

- [Documentazione di Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK di Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [App a file singolo .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->