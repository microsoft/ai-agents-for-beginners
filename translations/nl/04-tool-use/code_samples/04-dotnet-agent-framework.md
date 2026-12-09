# 🛠️ Geavanceerd toolgebruik met Microsoft Foundry (Responses API) (.NET)

## 📋 Leerdoelen

Dit notebook demonstreert integratiepatronen voor tools op ondernemingsniveau met behulp van het Microsoft Agent Framework in .NET met Microsoft Foundry (Responses API). Je leert geavanceerde agents te bouwen met meerdere gespecialiseerde tools, waarbij je gebruikmaakt van de sterke typering van C# en de enterprise-functies van .NET.

### Geavanceerde mogelijkheden van tools die je onder de knie krijgt

- 🔧 **Architectuur met meerdere tools**: Agents bouwen met meerdere gespecialiseerde mogelijkheden
- 🎯 **Typeveilige uitvoering van tools**: Gebruikmaken van de compile-time-validatie van C#
- 📊 **Toolpatronen voor ondernemingen**: Productiegerichte toolontwerpen en foutafhandeling
- 🔗 **Compositie van tools**: Tools combineren voor complexe bedrijfsworkflows

## 🎯 Voordelen van de .NET-toolarchitectuur

### Toolfuncties voor ondernemingen

- **Compile-time-validatie**: Sterke typering garandeert de juistheid van toolparameters
- **Dependency-injectie**: Integratie van IoC-containers voor toolbeheer
- **Async/await-patronen**: Niet-blokkerende uitvoering van tools met correct resourcebeheer
- **Gestructureerde logging**: Ingebouwde loggingintegratie voor het bewaken van de uitvoering van tools

### Productiegerichte patronen

- **Uitzonderingsafhandeling**: Uitgebreid foutbeheer met getypeerde uitzonderingen
- **Resourcebeheer**: Correcte vrijgavepatronen en geheugenbeheer
- **Prestatiebewaking**: Ingebouwde metrieken en prestatiemeters
- **Configuratiebeheer**: Typeveilige configuratie met validatie

## 🔧 Technische architectuur

### Kernonderdelen van .NET-tools

- **Microsoft.Extensions.AI**: Uniforme abstractielaag voor tools
- **Microsoft.Agents.AI**: Toolorkestratie op ondernemingsniveau
- **Microsoft Foundry (Responses API)**: Hoogwaardige API-client met connection pooling

### Uitvoeringspijplijn voor tools

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Toolcategorieën en -patronen

### 1. **Tools voor gegevensverwerking**

- **Invoervalidatie**: Sterke typering met data-annotaties
- **Transformatiebewerkingen**: Typeveilige gegevensconversie en -opmaak
- **Bedrijfslogica**: Domeinspecifieke tools voor berekeningen en analyses
- **Uitvoeropmaak**: Gestructureerde responsgeneratie

### 2. **Integratietools** 

- **API-connectors**: Integratie van RESTful-services met HttpClient
- **Databasetools**: Entity Framework-integratie voor gegevenstoegang
- **Bestandsbewerkingen**: Veilige bestandssysteembewerkingen met validatie
- **Externe services**: Integratiepatronen voor services van derden

### 3. **Hulpmiddelen**

- **Tekstverwerking**: Hulpprogramma's voor tekenreeksmanipulatie en -opmaak
- **Datum-/tijdsbewerkingen**: Cultuurbewuste datum-/tijdsb berekeningen
- **Wiskundige tools**: Nauwkeurige berekeningen en statistische bewerkingen
- **Validatietools**: Validatie van bedrijfsregels en gegevenscontrole

Klaar om agents op ondernemingsniveau te bouwen met krachtige, typeveilige toolmogelijkheden in .NET? Laten we professionele oplossingen ontwerpen! 🏢⚡

## 🚀 Aan de slag

De agents in dit voorbeeld worden binnen het proces uitgevoerd. Ze gebruiken de Responses API van het project voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; in de voorbeelden wordt expliciet ingestemd met deze diagnostische meldingen.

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Of gebruik de dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Zie [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) voor de volledige code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->