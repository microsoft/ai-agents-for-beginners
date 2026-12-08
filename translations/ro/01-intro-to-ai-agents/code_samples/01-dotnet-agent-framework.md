# 🌍 Agent de călătorie AI cu Microsoft Agent Framework (.NET)

## 📋 Prezentarea scenariului

Acest exemplu demonstrează cum să construiești un agent inteligent de planificare a călătoriilor folosind Microsoft Agent Framework pentru .NET. Agentul poate genera automat itinerare personalizate pentru excursii de o zi către destinații aleatorii din întreaga lume.

### Funcționalități principale:

- 🎲 **Selectarea aleatorie a destinației**: Folosește un instrument personalizat pentru a alege destinații de vacanță
- 🗺️ **Planificarea inteligentă a călătoriei**: Creează itinerare detaliate, zi de zi
- 🔄 **Transmitere în flux în timp real**: Acceptă atât răspunsuri imediate, cât și răspunsuri transmise în flux
- 🛠️ **Integrarea instrumentelor personalizate**: Demonstrează cum să extinzi capacitățile agentului

## 🔧 Arhitectură tehnică

### Tehnologii de bază

- **Microsoft Agent Framework**: Cea mai recentă implementare .NET pentru dezvoltarea agenților AI
- **Microsoft Foundry (Responses API)**: Folosește Microsoft Foundry Responses API pentru inferența modelului
- **Azure Identity**: Autentificare securizată prin `AzureCliCredential` (`az login`)
- **Configurare securizată**: Gestionarea endpointurilor bazată pe mediu

### Componente principale

1. **AIAgent**: Orchestratorul principal al agentului, care gestionează fluxul conversației
2. **Instrumente personalizate**: Funcția `GetRandomDestination()` disponibilă pentru agent
3. **Clientul Responses**: Interfață de conversație bazată pe Microsoft Foundry Responses
4. **Suport pentru transmitere în flux**: Capacități de generare a răspunsurilor în timp real

### Model de integrare

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Primii pași

Agenții din acest exemplu rulează în proces. Aceștia apelează API-ul Responses al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca experimentale; exemplele acceptă explicit aceste diagnostice.

### Cerințe preliminare

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune ulterioară
- Un [abonament Azure](https://azure.microsoft.com/free/) cu un proiect Microsoft Foundry și o implementare de model compatibilă cu Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — autentifică-te cu `az login`

### Variabile de mediu necesare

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

### Codul exemplului

Pentru a rula exemplul de cod,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Sau folosind dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consultă [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) pentru codul complet.

## 🎓 Idei principale

1. **Arhitectura agenților**: Microsoft Agent Framework oferă o abordare clară și sigură din punctul de vedere al tipurilor pentru construirea agenților AI în .NET
2. **Integrarea instrumentelor**: Funcțiile decorate cu atributele `[Description]` devin instrumente disponibile pentru agent
3. **Gestionarea configurației**: Variabilele de mediu și gestionarea securizată a acreditărilor respectă cele mai bune practici .NET
4. **Microsoft Foundry Responses API**: Agentul folosește Microsoft Foundry Responses API prin SDK-ul Azure.AI.Projects

## 🔗 Resurse suplimentare

- [Documentația Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-uri Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicații .NET cu un singur fișier](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->