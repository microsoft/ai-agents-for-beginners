# 🎨 Agentische ontwerppatronen met Microsoft Foundry (Responses API) (.NET)

## 📋 Leerdoelen

Dit voorbeeld demonstreert ontwerppatronen op ondernemingsniveau voor het bouwen van intelligente agents met het Microsoft Agent Framework in .NET en Microsoft Foundry (Responses API) integratie. Je leert professionele patronen en architecturale benaderingen die agents geschikt maken voor productie, onderhoudbaar en schaalbaar.

### Ontwerppatronen voor ondernemingen

- 🏭 **Factory-patroon**: Gestandaardiseerde creatie van agents met dependency injection
- 🔧 **Builder-patroon**: Vloeiende configuratie en inrichting van agents
- 🧵 **Threadveilige patronen**: Gelijktijdig gespreksbeheer
- 📋 **Repository-patroon**: Georganiseerd beheer van tools en mogelijkheden

## 🎯 Architecturale voordelen die specifiek zijn voor .NET

### Functies voor ondernemingen

- **Sterke typering**: Validatie tijdens compilatie en ondersteuning voor IntelliSense
- **Dependency injection**: Integratie met de ingebouwde DI-container
- **Configuratiebeheer**: IConfiguration- en Options-patronen
- **Async/Await**: Eersteklas ondersteuning voor asynchroon programmeren

### Productiegerichte patronen

- **Integratie van logging**: Ondersteuning voor ILogger en gestructureerde logging
- **Healthchecks**: Ingebouwde bewaking en diagnostiek
- **Configuratievalidatie**: Sterke typering met data-annotaties
- **Foutafhandeling**: Gestructureerd beheer van uitzonderingen

## 🔧 Technische architectuur

### Kernonderdelen van .NET

- **Microsoft.Extensions.AI**: Uniforme abstracties voor AI-services
- **Microsoft.Agents.AI**: Framework voor orkestratie van agents voor ondernemingen
- **Microsoft Foundry (Responses API)**: Patronen voor hoogwaardige API-clients
- **Configuratiesysteem**: Integratie met appsettings.json en de omgeving

### Implementatie van ontwerppatronen

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Gedemonstreerde patronen voor ondernemingen

### 1. **Creatiepatronen**

- **Agent factory**: Gecentraliseerde creatie van agents met consistente configuratie
- **Builder-patroon**: Vloeiende API voor complexe configuratie van agents
- **Singleton-patroon**: Gedeelde resources en configuratiebeheer
- **Dependency injection**: Losse koppeling en testbaarheid

### 2. **Gedragspatronen**

- **Strategiepatroon**: Verwisselbare strategieën voor tooluitvoering
- **Commandpatroon**: Ingekapselde agentbewerkingen met ongedaan maken/opnieuw uitvoeren
- **Observerpatroon**: Gebeurtenisgestuurd beheer van de levenscyclus van agents
- **Template Method**: Gestandaardiseerde workflows voor agentuitvoering

### 3. **Structurele patronen**

- **Adapterpatroon**: Microsoft Foundry (Responses API) integratielaag
- **Decoratorpatroon**: Uitbreiding van agentmogelijkheden
- **Facade-patroon**: Vereenvoudigde interfaces voor interactie met agents
- **Proxy-patroon**: Lazygeladen en cachen voor betere prestaties

## 📚 Ontwerpprincipes voor .NET

### SOLID-principes

- **Enkelvoudige verantwoordelijkheid**: Elk onderdeel heeft één duidelijk doel
- **Open/Gesloten**: Uitbreidbaar zonder wijzigingen
- **Substitutie van Liskov**: Op interfaces gebaseerde toolimplementaties
- **Interfacesegregatie**: Gerichte, samenhangende interfaces
- **Dependency inversion**: Vertrouw op abstracties, niet op concrete implementaties

### Clean Architecture

- **Domeinlaag**: Kernabstracties voor agents en tools
- **Applicatielaag**: Orkestratie en workflows van agents
- **Infrastructuurlaag**: Microsoft Foundry (Responses API) integratie en externe services
- **Presentatielaag**: Gebruikersinteractie en opmaak van antwoorden

## 🔒 Aandachtspunten voor ondernemingen

### Beveiliging

- **Referentiegegevens beheren**: API-sleutels veilig verwerken met IConfiguration
- **Invoervalidatie**: Sterke typering en validatie met data-annotaties
- **Uitvoer opschonen**: Veilige verwerking en filtering van antwoorden
- **Auditlogging**: Uitgebreide registratie van bewerkingen

### Prestaties

- **Async-patronen**: Niet-blokkerende I/O-bewerkingen
- **Verbindingspooling**: Efficiënt beheer van HTTP-clients
- **Caching**: Antwoorden cachen voor betere prestaties
- **Resourcebeheer**: Patronen voor correcte vrijgave en opschoning

### Schaalbaarheid

- **Threadveiligheid**: Ondersteuning voor gelijktijdige uitvoering van agents
- **Resourcepooling**: Efficiënt gebruik van resources
- **Belastingsbeheer**: Rate limiting en afhandeling van backpressure
- **Bewaking**: Prestatiestatistieken en healthchecks

## 🚀 Productie-implementatie

- **Configuratiebeheer**: Omgevingsspecifieke instellingen
- **Loggingstrategie**: Gestructureerde logging met correlatie-ID's
- **Foutafhandeling**: Globale afhandeling van uitzonderingen met passend herstel
- **Bewaking**: Application Insights en prestatiemeters
- **Testen**: Patronen voor unit-, integratie- en belastingstests

Klaar om intelligente agents op ondernemingsniveau te bouwen met .NET? Laten we een robuuste architectuur ontwerpen! 🏢✨

## 🚀 Aan de slag

De agents in dit voorbeeld worden in proces uitgevoerd. Ze roepen de Responses API van het project aan voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. Sommige typen voor Responses en tools zijn in de vastgezette SDK-pakketten experimenteel; in de voorbeelden worden die diagnostische meldingen expliciet onderdrukt.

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Of met de dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Bekijk [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) voor de volledige code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->