# 🤝 Enterprise-workflowsystemen met meerdere agents (.NET)

## 📋 Leerdoelen

Dit notitieboekje laat zien hoe je geavanceerde workflowsystemen met meerdere agents op ondernemingsniveau bouwt met behulp van het Microsoft Agent Framework in .NET met Microsoft Foundry (Responses API). Je leert meerdere gespecialiseerde agents te orkestreren die via gestructureerde workflows samenwerken, en daarbij de ondernemingsfuncties van .NET te benutten voor productierijpe oplossingen.

**Mogelijkheden van systemen met meerdere agents op ondernemingsniveau die je gaat bouwen:**
- 👥 **Samenwerking tussen agents**: Typeveilige coördinatie van agents met validatie tijdens het compileren
- 🔄 **Workfloworkestratie**: Declaratieve workflowdefinitie met de asynchrone patronen van .NET
- 🎭 **Rolspecialisatie**: Sterk getypeerde persoonlijkheden en expertisedomeinen van agents
- 🏢 **Integratie op ondernemingsniveau**: Productierijpe patronen met monitoring en foutafhandeling

## ⚙️ Vereisten en installatie

De agents in dit voorbeeld worden binnen het proces uitgevoerd. Ze roepen de Responses API van het project aan voor modelinferentie; het zijn geen agentversies die in Foundry zijn geregistreerd. Sommige Responses- en tooltypen in de vastgezette SDK-pakketten zijn experimenteel; in de voorbeelden wordt expliciet gekozen voor het gebruik van deze diagnostische meldingen.

**Ontwikkelomgeving:**
- .NET 10 SDK of hoger
- Visual Studio met ondersteuning voor .NET 10 of VS Code met de C#-extensie
- Microsoft Foundry-project met een modelimplementatie die Responses ondersteunt; meld je aan met `az login`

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

De volledige werkende code voor deze les staat in het bijbehorende C#-bestand: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Het voorbeeld uitvoeren:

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

Dit workflowsysteem met meerdere agents maakt een hotelreisaanbevelingsdienst met twee gespecialiseerde agents:

1. **FrontDesk-agent**: Een reisagent die activiteiten en locaties aanbeveelt
2. **Concierge-agent**: Beoordeelt aanbevelingen om authentieke ervaringen buiten de toeristische gebaande paden te waarborgen

De agents werken samen in een workflow waarin:
- De FrontDesk-agent het initiële reisverzoek ontvangt
- De Concierge-agent de aanbeveling beoordeelt en verfijnt
- De workflow antwoorden in realtime streamt

## Kernconcepten

### Coördinatie van agents
Het voorbeeld laat typeveilige coördinatie van agents zien met behulp van het Microsoft Agent Framework, met validatie tijdens het compileren.

### Workfloworkestratie
Gebruikt declaratieve workflowdefinitie met de asynchrone patronen van .NET om meerdere agents in een pijplijn met elkaar te verbinden.

### Streaming van antwoorden
Implementeert realtime streaming van antwoorden van agents met behulp van asynchrone enumerables en een gebeurtenisgestuurde architectuur.

### Integratie op ondernemingsniveau
Toont productierijpe patronen, waaronder:
- Configuratie van omgevingsvariabelen
- Veilige beheer van referenties
- Foutafhandeling
- Asynchrone gebeurtenisverwerking

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->