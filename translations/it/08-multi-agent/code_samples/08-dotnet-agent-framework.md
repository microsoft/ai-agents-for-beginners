# 🤝 Sistemi di workflow multi-agente per aziende (.NET)

## 📋 Obiettivi di apprendimento

Questo notebook mostra come creare sofisticati sistemi multi-agente di livello aziendale usando Microsoft Agent Framework in .NET con Microsoft Foundry (Responses API). Imparerai a orchestrare più agenti specializzati che collaborano tramite workflow strutturati, sfruttando le funzionalità aziendali di .NET per soluzioni pronte per la produzione.

**Funzionalità multi-agente aziendali che creerai:**
- 👥 **Collaborazione tra agenti**: Coordinamento degli agenti con sicurezza dei tipi e convalida in fase di compilazione
- 🔄 **Orchestrazione dei workflow**: Definizione dichiarativa dei workflow con i pattern asincroni di .NET
- 🎭 **Specializzazione dei ruoli**: Personalità degli agenti e aree di competenza fortemente tipizzate
- 🏢 **Integrazione aziendale**: Pattern pronti per la produzione con monitoraggio e gestione degli errori

## ⚙️ Prerequisiti e configurazione

Gli agenti di questo esempio vengono eseguiti all'interno del processo. Chiamano la Responses API del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. I pacchetti SDK bloccati su versioni specifiche contrassegnano alcuni tipi Responses e di strumenti come sperimentali; gli esempi accettano esplicitamente queste segnalazioni diagnostiche.

**Ambiente di sviluppo:**
- .NET 10 SDK o versioni successive
- Visual Studio con supporto per .NET 10 o VS Code con C# estensione
- Progetto Microsoft Foundry con una distribuzione di modello compatibile con Responses; accedi con `az login`

**Pacchetti NuGet richiesti:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configurazione dell'ambiente** (variabili della shell o un file `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Esempio di codice

Il codice completo e funzionante di questa lezione è disponibile nel file C# file: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Per eseguire l'esempio:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Oppure usando .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Cosa mostra questo esempio

Questo sistema di workflow multi-agente crea un servizio di consigli di viaggio per hotel con due agenti specializzati:

1. **Agente della reception**: Un agente di viaggio che fornisce consigli su attività e luoghi
2. **Agente concierge**: Esamina i consigli per assicurarsi che propongano esperienze autentiche e non turistiche

Gli agenti collaborano in un workflow in cui:
- L'agente della reception riceve la richiesta di viaggio iniziale
- L'agente concierge esamina e perfeziona il consiglio
- Il workflow trasmette le risposte in tempo reale

## Concetti chiave

### Coordinamento degli agenti
L'esempio mostra il coordinamento degli agenti con sicurezza dei tipi usando Microsoft Agent Framework e la convalida in fase di compilazione.

### Orchestrazione dei workflow
Usa una definizione dichiarativa dei workflow con i pattern asincroni di .NET per collegare più agenti in una pipeline.

### Risposte in streaming
Implementa lo streaming in tempo reale delle risposte degli agenti usando enumerabili asincroni e un'architettura basata su eventi.

### Integrazione aziendale
Mostra pattern pronti per la produzione, tra cui:
- Configurazione tramite variabili d'ambiente
- Gestione sicura delle credenziali
- Gestione degli errori
- Elaborazione asincrona degli eventi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->