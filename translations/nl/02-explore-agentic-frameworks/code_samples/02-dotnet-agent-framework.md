# 🔍 Microsoft Agent Framework verkennen - Basisagent (.NET)

## 📋 Leerdoelen

In dit voorbeeld verken je de fundamentele concepten van het Microsoft Agent Framework aan de hand van een basisimplementatie van een agent in .NET. Je leert de belangrijkste agentische patronen en begrijpt hoe intelligente agents onder de motorkap werken met C# en het .NET-ecosysteem.

### Wat je gaat ontdekken

- 🏗️ **Agentarchitectuur**: De basisstructuur van AI-agents in .NET begrijpen
- 🛠️ **Integratie van tools**: Hoe agents externe functies gebruiken om hun mogelijkheden uit te breiden  
- 💬 **Gespreksverloop**: Meerdere gespreksbeurten en context beheren met sessiebeheer
- 🔧 **Configuratiepatronen**: Aanbevolen procedures voor het instellen en beheren van agents in .NET

## 🎯 Behandelde kernconcepten

### Principes van agentische frameworks

- **Autonomie**: Hoe agents zelfstandig beslissingen nemen met .NET AI-abstracties
- **Reactiviteit**: Reageren op veranderingen in de omgeving en gebruikersinvoer
- **Proactiviteit**: Initiatief nemen op basis van doelen en context
- **Sociale vaardigheid**: Interactie via natuurlijke taal met agentsessies

### Technische componenten

- **AIAgent**: Kernorkestratie van agents en gespreksbeheer (.NET)
- **Toolfuncties**: De mogelijkheden van agents uitbreiden met C#-methoden en -attributen
- **Microsoft Foundry-integratie**: Taalmodellen gebruiken via de Microsoft Foundry Responses API
- **Veilige configuratie**: Endpointbeheer op basis van de omgeving

## 🔧 Technische stack

### Kerntechnologieën

- Microsoft Agent Framework (.NET)
- Integratie met Microsoft Foundry (Responses API)
- Azure.AI.Projects-clientpatronen
- Omgevingsgebaseerde configuratie vanuit de procesomgeving

### Mogelijkheden van agents

- Begrip en generatie van natuurlijke taal
- Functieaanroepen en toolgebruik met C#-attributen
- Contextbewuste antwoorden met gesprekssessies
- Uitbreidbare architectuur met patronen voor dependency injection

## 📚 Vergelijking van frameworks

Dit voorbeeld demonstreert de aanpak van Microsoft Agent Framework in vergelijking met andere agentische frameworks:

| Functie | Microsoft Agent Framework | Andere frameworks |
|---------|-------------------------|------------------|
| **Integratie** | Oorspronkelijk Microsoft-ecosysteem | Wisselende compatibiliteit |
| **Eenvoud** | Schone, intuïtieve API | Vaak complexe configuratie |
| **Uitbreidbaarheid** | Eenvoudige toolintegratie | Afhankelijk van het framework |
| **Klaar voor ondernemingen** | Gebouwd voor productie | Verschilt per framework |

## 🚀 Aan de slag

De agents in dit voorbeeld worden in het proces uitgevoerd. Ze roepen de Responses API van het project aan voor inferentie met het model; het zijn geen geregistreerde agentversies in Foundry. De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; de voorbeelden schakelen expliciet in voor deze diagnostische meldingen.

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

Voer het codevoorbeeld als volgt uit:

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Of met de dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Zie [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) voor de volledige code.

## 🎓 Belangrijkste inzichten

1. **Agentarchitectuur**: Het Microsoft Agent Framework biedt een heldere, typeveilige aanpak voor het bouwen van AI-agents in .NET
2. **Integratie van tools**: Functies met `[Description]`-attributen worden beschikbare tools voor de agent
3. **Gesprekscontext**: Sessiebeheer maakt gesprekken met meerdere beurten en volledig contextbewustzijn mogelijk
4. **Configuratiebeheer**: Omgevingsvariabelen en veilige verwerking van referenties volgen de aanbevolen procedures voor .NET
5. **Microsoft Foundry Responses API**: De agent gebruikt de Microsoft Foundry Responses API via de Azure.AI.Projects SDK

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