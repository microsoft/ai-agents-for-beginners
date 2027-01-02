# 🌍 AI-reisagent met Microsoft Agent Framework (.NET)

## 📋 Scenario-overzicht

Dit voorbeeld laat zien hoe u met Microsoft Agent Framework voor .NET een intelligente reisplanningsagent bouwt. De agent kan automatisch gepersonaliseerde dagtriproutes genereren voor willekeurige bestemmingen over de hele wereld.

### Belangrijkste mogelijkheden:

- 🎲 **Willekeurige bestemming selecteren**: Gebruikt een aangepaste tool om vakantiebestemmingen te kiezen
- 🗺️ **Intelligente reisplanning**: Maakt gedetailleerde reisroutes voor elke dag
- 🔄 **Realtime streaming**: Ondersteunt zowel directe als gestreamde reacties
- 🛠️ **Integratie van aangepaste tools**: Laat zien hoe agentmogelijkheden kunnen worden uitgebreid

## 🔧 Technische architectuur

### Kerntechnologieën

- **Microsoft Agent Framework**: Nieuwste .NET-implementatie voor de ontwikkeling van AI-agents
- **Microsoft Foundry (Responses API)**: Gebruikt de Microsoft Foundry Responses API voor modelinferentie
- **Azure Identity**: Veilig aanmelden via `AzureCliCredential` (`az login`)
- **Beveiligde configuratie**: Endpointbeheer op basis van omgevingsvariabelen

### Belangrijkste onderdelen

1. **AIAgent**: De belangrijkste agentorkestrator die de gespreksstroom afhandelt
2. **Aangepaste tools**: `GetRandomDestination()` functie die beschikbaar is voor de agent
3. **Responses-client**: Op Microsoft Foundry Responses gebaseerde gespreksinterface
4. **Ondersteuning voor streaming**: Mogelijkheden voor het genereren van reacties in realtime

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

De agents in dit voorbeeld worden in-process uitgevoerd. Ze roepen de Responses API van het project aan voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; in de voorbeelden wordt expliciet ingestemd met deze diagnostische meldingen.

### Vereisten

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) of hoger
- Een [Azure-abonnement](https://azure.microsoft.com/free/) met een Microsoft Foundry-project en een modelimplementatie die Responses ondersteunt
- De [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — meld u aan met `az login`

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

Als u het codevoorbeeld wilt uitvoeren,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Of met de dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Zie [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) voor de volledige code.

## 🎓 Belangrijkste punten

1. **Agentarchitectuur**: Microsoft Agent Framework biedt een heldere, typeveilige aanpak voor het bouwen van AI-agents in .NET
2. **Toolintegratie**: Functies die zijn voorzien van `[Description]` attributen worden beschikbare tools voor de agent
3. **Configuratiebeheer**: Omgevingsvariabelen en veilige referentieafhandeling volgen de aanbevolen .NET-praktijken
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