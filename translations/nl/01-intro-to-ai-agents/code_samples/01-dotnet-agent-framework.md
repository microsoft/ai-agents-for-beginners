# 🌍 AI-reisagent met Microsoft Agent Framework (.NET)

## 📋 Scenario-overzicht

Dit voorbeeld laat zien hoe je met het Microsoft Agent Framework voor .NET een intelligente reisplanningsagent bouwt. De agent kan automatisch gepersonaliseerde dagtriproutes genereren voor willekeurige bestemmingen over de hele wereld.

### Belangrijkste mogelijkheden:

- 🎲 **Willekeurige bestemming selecteren**: Gebruikt een aangepaste tool om vakantiebestemmingen te kiezen
- 🗺️ **Intelligente reisplanning**: Maakt gedetailleerde routes voor elke dag
- 🔄 **Realtime streaming**: Ondersteunt zowel directe als gestreamde antwoorden
- 🛠️ **Integratie van aangepaste tools**: Laat zien hoe je de mogelijkheden van een agent uitbreidt

## 🔧 Technische architectuur

### Kerntechnologieën

- **Microsoft Agent Framework**: De nieuwste .NET-implementatie voor de ontwikkeling van AI-agenten
- **Microsoft Foundry (Responses API)**: Gebruikt de Microsoft Foundry Responses API voor modelinferentie
- **Azure Identity**: Veilige aanmelding via `AzureCliCredential` (`az login`)
- **Veilige configuratie**: Beheer van eindpunten op basis van omgevingsvariabelen

### Belangrijkste onderdelen

1. **AIAgent**: De belangrijkste agentorkestrator die de gespreksstroom afhandelt
2. **Aangepaste tools**: De functie `GetRandomDestination()` is beschikbaar voor de agent
3. **Responses-client**: Gespreksinterface op basis van Microsoft Foundry Responses
4. **Streamingondersteuning**: Mogelijkheden voor het genereren van realtime antwoorden

### Integratiepatroon

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Aan de slag

De agenten in dit voorbeeld worden in-process uitgevoerd. Ze roepen de Responses API van het project aan voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; de voorbeelden schakelen expliciet in op die diagnostische meldingen.

### Vereisten

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) of hoger
- Een [Azure-abonnement](https://azure.microsoft.com/free/) met een Microsoft Foundry-project en een modelimplementatie die Responses ondersteunt
- De [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — meld je aan met `az login`

### Vereiste omgevingsvariabelen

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

### Voorbeeldcode

Voer het volgende uit om het codevoorbeeld uit te voeren:

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Of gebruik de dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Zie [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) voor de volledige code.

## 🎓 Belangrijkste inzichten

1. **Agentarchitectuur**: Het Microsoft Agent Framework biedt een overzichtelijke, typeveilige aanpak voor het bouwen van AI-agenten in .NET
2. **Toolintegratie**: Functies met `[Description]`-kenmerken worden beschikbare tools voor de agent
3. **Configuratiebeheer**: Omgevingsvariabelen en veilige verwerking van referenties volgen de best practices van .NET
4. **Microsoft Foundry Responses API**: De agent gebruikt de Microsoft Foundry Responses API via de Azure.AI.Projects SDK

## 🔗 Aanvullende bronnen

- [Documentatie van Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK's](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-apps met één bestand](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->