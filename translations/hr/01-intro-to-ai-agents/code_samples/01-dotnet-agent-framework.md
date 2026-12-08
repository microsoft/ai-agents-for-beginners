# 🌍 AI putni agent s Microsoft Agent Frameworkom (.NET)

## 📋 Pregled scenarija

Ovaj primjer pokazuje kako izraditi inteligentnog agenta za planiranje putovanja pomoću okvira Microsoft Agent Framework za .NET. Agent može automatski generirati personalizirane itinerare za jednodnevne izlete na nasumična odredišta diljem svijeta.

### Ključne mogućnosti:

- 🎲 **Odabir nasumičnog odredišta**: Koristi prilagođeni alat za odabir mjesta za odmor
- 🗺️ **Inteligentno planiranje putovanja**: Izrađuje detaljne itinerare po danima
- 🔄 **Strujanje u stvarnom vremenu**: Podržava trenutačne odgovore i odgovore koji se šalju postupno
- 🛠️ **Integracija prilagođenih alata**: Pokazuje kako proširiti mogućnosti agenta

## 🔧 Tehnička arhitektura

### Temeljne tehnologije

- **Microsoft Agent Framework**: Najnovija implementacija za .NET za razvoj AI agenata
- **Microsoft Foundry (Responses API)**: Za zaključivanje modela koristi Microsoft Foundry Responses API
- **Azure Identity**: Sigurna prijava putem `AzureCliCredential` (`az login`)
- **Sigurna konfiguracija**: Upravljanje krajnjim točkama na temelju okruženja

### Ključne komponente

1. **AIAgent**: Glavni orkestrator agenta koji upravlja tijekom razgovora
2. **Prilagođeni alati**: Funkcija `GetRandomDestination()` dostupna agentu
3. **Responses Client**: Sučelje za razgovor temeljeno na Microsoft Foundry Responsesu
4. **Podrška za strujanje**: Mogućnosti generiranja odgovora u stvarnom vremenu

### Obrazac integracije

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Početak rada

Agenti u ovom primjeru izvode se unutar procesa. Za zaključivanje modela pozivaju projektnu Responses API; nisu registrirane verzije agenata u Foundryju. Pribadačeni SDK paketi označavaju neke vrste Responsesa i alata kao eksperimentalne; primjeri izričito uključuju te dijagnostičke poruke.

### Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji
- [Pretplata na Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry i implementacijom modela koja podržava Responses API
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se pomoću `az login`

### Obavezne varijable okruženja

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

### Primjer koda

Za pokretanje primjera koda,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Ili pomoću dotnet CLI-ja:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Cjeloviti kod potražite u datoteci [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Ključne spoznaje

1. **Arhitektura agenta**: Microsoft Agent Framework pruža jednostavan, tipski siguran pristup izradi AI agenata u .NET-u
2. **Integracija alata**: Funkcije označene atributima `[Description]` postaju alati dostupni agentu
3. **Upravljanje konfiguracijom**: Varijable okruženja i sigurno rukovanje vjerodajnicama slijede najbolje prakse za .NET
4. **Microsoft Foundry Responses API**: Agent koristi Microsoft Foundry Responses API putem SDK-a Azure.AI.Projects

## 🔗 Dodatni resursi

- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-ovi za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET aplikacije s jednom datotekom](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->