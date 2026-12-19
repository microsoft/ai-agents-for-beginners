# Workflow-systemen voor meerdere agents in ondernemingen (.NET)

## 📋 Leerdoelen

In dit notebook zie je hoe je geavanceerde multi-agentsystemen voor ondernemingen bouwt met het Microsoft Agent Framework in .NET en Microsoft Foundry (Responses API). Je leert hoe je meerdere gespecialiseerde agents orkestreert die samenwerken via gestructureerde workflows, waarbij je de enterprisefuncties van .NET benut voor productierijpe oplossingen.

**Enterprisefunctionaliteit voor meerdere agents die je gaat bouwen:**
- 👥 **Samenwerking tussen agents**: Typeveilige coördinatie van agents met validatie tijdens het compileren
- 🔄 **Workfloworkestratie**: Declaratieve workflowdefinitie met de asynchrone patronen van .NET
- 🎭 **Specialisatie van rollen**: Sterk getypeerde persoonlijkheden en expertisedomeinen voor agents
- 🏢 **Integratie in bedrijfsomgevingen**: Productierijpe patronen met monitoring en foutafhandeling

## ⚙️ Vereisten en installatie

De agents in dit voorbeeld worden uitgevoerd in hetzelfde proces. Ze gebruiken de Responses API van het project voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. In de vastgezette SDK-pakketten zijn sommige Responses- en tooltypen experimenteel; de voorbeelden schakelen expliciet in op de bijbehorende diagnostische meldingen.

**Ontwikkelomgeving:**
- .NET 10 SDK of hoger
- Visual Studio met ondersteuning voor .NET 10 of VS Code met C# extensie
- Microsoft Foundry-project met een modeldeployment die Responses ondersteunt; meld je aan met `az login`

**Vereiste NuGet-pakketten:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Omgevingsconfiguratie** (shellvariabelen of een niet bijgehouden `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Codevoorbeeld

De volledige werkende code voor deze les is beschikbaar in het bijbehorende C# bestand: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Voer het voorbeeld als volgt uit:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Of met de .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Wat dit voorbeeld laat zien

Dit multi-agentworkflowsysteem biedt een hotel- en reisaanbevelingsdienst met twee gespecialiseerde agents:

1. **FrontDesk-agent**: Een reisagent die aanbevelingen doet voor activiteiten en locaties
2. **Concierge-agent**: Beoordeelt de aanbevelingen om ervoor te zorgen dat de ervaringen authentiek zijn en niet toeristisch

De agents werken samen in een workflow waarin:
- De FrontDesk-agent het oorspronkelijke reisverzoek ontvangt
- De Concierge-agent de aanbeveling beoordeelt en verfijnt
- De workflow reacties in realtime streamt

## Belangrijke concepten

### Coördinatie van agents
Het voorbeeld laat zien hoe je agents typeveilig coördineert met het Microsoft Agent Framework, met validatie tijdens het compileren.

### Workfloworkestratie
Maakt gebruik van declaratieve workflowdefinitie en de asynchrone patronen van .NET om meerdere agents in een pipeline met elkaar te verbinden.

### Gestreamde reacties
Implementeert het streamen van agentreacties in realtime met asynchrone enumerables en een gebeurtenisgestuurde architectuur.

### Integratie in bedrijfsomgevingen
Toont productierijpe patronen, waaronder:
- Configuratie met omgevingsvariabelen
- Veilig beheer van referenties
- Foutafhandeling
- Asynchrone gebeurtenisverwerking

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->