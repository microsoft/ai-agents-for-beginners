# 🎨 Agentic ontwerppatronen met Microsoft Foundry (Responses API) (.NET)

## 📋 Leerdoelen

Dit voorbeeld demonstreert ontwerppatronen van enterprise-niveau voor het bouwen van intelligente agents met behulp van het Microsoft Agent Framework in .NET, geïntegreerd met Microsoft Foundry (Responses API). Je leert professionele patronen en architecturale benaderingen die agents productieklaar, onderhoudbaar en schaalbaar maken.

### Ontwerppatronen voor ondernemingen

- 🏭 **Factory-patroon**: Gestandaardiseerde agentcreatie met dependency injection
- 🔧 **Builder-patroon**: Vloeiende agentconfiguratie en -instelling
- 🧵 **Thread-safe patronen**: Beheer van gelijktijdige gesprekken
- 📋 **Repository-patroon**: Georganiseerd beheer van tools en mogelijkheden

## 🎯 Architecturale voordelen specifiek voor .NET

### Enterprisefuncties

- **Sterke typering**: Validatie tijdens het compileren en ondersteuning voor IntelliSense
- **Dependency injection**: Integratie met de ingebouwde DI-container
- **Configuratiebeheer**: IConfiguration- en Options-patronen
- **Async/Await**: Eersteklas ondersteuning voor asynchroon programmeren

### Productieklaar gemaakte patronen

- **Integratie van logging**: Ondersteuning voor ILogger en gestructureerde logging
- **Healthchecks**: Ingebouwde bewaking en diagnostiek
- **Configuratievalidatie**: Sterke typering met data-annotaties
- **Foutafhandeling**: Gestructureerd uitzonderingsbeheer

## 🔧 Technische architectuur

### Kerncomponenten van .NET

- **Microsoft.Extensions.AI**: Uniforme abstracties voor AI-services
- **Microsoft.Agents.AI**: Enterpriseframework voor agentorkestratie
- **Microsoft Foundry (Responses API)**: Patronen voor hoogwaardige API-clients
- **Configuratiesysteem**: Integratie van appsettings.json en omgevingsinstellingen

### Implementatie van ontwerppatronen

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Gedemonstreerde enterprisepatronen

### 1. **Creational-patronen**

- **Agent Factory**: Gecentraliseerde agentcreatie met consistente configuratie
- **Builder-patroon**: Vloeiende API voor complexe agentconfiguratie
- **Singleton-patroon**: Gedeelde resources en configuratiebeheer
- **Dependency injection**: Losse koppeling en testbaarheid

### 2. **Behavioral-patronen**

- **Strategy-patroon**: Onderling verwisselbare strategieën voor tooluitvoering
- **Command-patroon**: Ingekapselde agentbewerkingen met ongedaan maken/opnieuw uitvoeren
- **Observer-patroon**: Gebeurtenisgestuurd beheer van de levenscyclus van agents
- **Template Method**: Gestandaardiseerde workflows voor agentuitvoering

### 3. **Structural-patronen**

- **Adapter-patroon**: Integratielaag voor Microsoft Foundry (Responses API)
- **Decorator-patroon**: Uitbreiding van agentmogelijkheden
- **Facade-patroon**: Vereenvoudigde interfaces voor agentinteractie
- **Proxy-patroon**: Lazy loading en caching voor betere prestaties

## 📚 .NET-ontwerpprincipes

### SOLID-principes

- **Single Responsibility**: Elke component heeft één duidelijk doel
- **Open/Closed**: Uitbreidbaar zonder aanpassingen
- **Liskov Substitution**: Op interfaces gebaseerde toolimplementaties
- **Interface Segregation**: Gerichte, samenhangende interfaces
- **Dependency Inversion**: Afhankelijk zijn van abstracties, niet van concrete implementaties

### Clean Architecture

- **Domeinlaag**: Kernabstracties voor agents en tools
- **Applicatielaag**: Agentorkestratie en workflows
- **Infrastructuurlaag**: Integratie met Microsoft Foundry (Responses API) en externe services
- **Presentatielaag**: Gebruikersinteractie en opmaak van antwoorden

## 🔒 Overwegingen voor ondernemingen

### Beveiliging

- **Referentiegegevensbeheer**: Veilige verwerking van API-sleutels met IConfiguration
- **Invoervalidatie**: Sterke typering en validatie van data-annotaties
- **Opschoning van uitvoer**: Veilige verwerking en filtering van antwoorden
- **Auditlogging**: Uitgebreide registratie van bewerkingen

### Prestaties

- **Async-patronen**: Niet-blokkerende I/O-bewerkingen
- **Verbindingspooling**: Efficiënt beheer van HTTP-clients
- **Caching**: Antwoordcaching voor betere prestaties
- **Resourcebeheer**: Correcte patronen voor vrijgave en opschoning

### Schaalbaarheid

- **Threadveiligheid**: Ondersteuning voor gelijktijdige agentuitvoering
- **Resourcepooling**: Efficiënt gebruik van resources
- **Belastingsbeheer**: Afhandeling van snelheidsbeperking en backpressure
- **Bewaking**: Prestatiestatistieken en healthchecks

## 🚀 Productie-implementatie

- **Configuratiebeheer**: Omgevingsspecifieke instellingen
- **Loggingstrategie**: Gestructureerde logging met correlatie-ID's
- **Foutafhandeling**: Globale uitzonderingsafhandeling met correct herstel
- **Bewaking**: Application Insights en prestatietellers
- **Testen**: Patronen voor unittests, integratietests en belastingtests

Klaar om intelligente agents van enterprise-niveau te bouwen met .NET? Laten we een robuuste architectuur ontwerpen! 🏢✨

## 🚀 Aan de slag

De agents in dit voorbeeld worden binnen het proces uitgevoerd. Ze roepen de Responses API van het project aan voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; de voorbeelden schakelen expliciet in voor deze diagnostische meldingen.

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

Zie [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) voor de volledige code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->