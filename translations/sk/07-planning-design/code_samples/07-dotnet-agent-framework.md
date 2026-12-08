# 🎯 Plánovanie a návrhové vzory s Microsoft Foundry (Responses API) (.NET)

## 📋 Ciele vzdelávania

Tento notebook demonštruje plánovacie a návrhové vzory na podnikovej úrovni na vytváranie inteligentných agentov pomocou Microsoft Agent Framework v .NET s Microsoft Foundry (Responses API). Naučíte sa vytvárať agentov, ktorí dokážu rozložiť zložité problémy, plánovať viacstupňové riešenia a vykonávať sofistikované pracovné postupy s podnikovými funkciami .NET.

## ⚙️ Požiadavky a nastavenie

Agenti v tejto ukážke sa spúšťajú v rámci procesu. Na odvodenie modelu volajú projektové rozhranie Responses API; nejde o verzie agentov zaregistrované vo Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; v príkladoch sa tieto diagnostické hlásenia výslovne povoľujú.

**Vývojové prostredie:**
- .NET 10 SDK alebo novšia verzia
- Visual Studio s podporou .NET 10 alebo VS Code s rozšírením C#
- Predplatné Azure s projektom Microsoft Foundry a nasadením modelu podporujúcim Responses
- Azure CLI — prihláste sa pomocou `az login`

**Požadované závislosti:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurácia prostredia (súbor .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Spustenie kódu

Táto lekcia obsahuje implementáciu .NET Single File App. Spustíte ju takto:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Alebo použite príkaz dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementácia kódu

Kompletná implementácia je dostupná v `07-dotnet-agent-framework.cs` a demonštruje:

- Načítanie konfigurácie prostredia pomocou DotNetEnv
- Konfiguráciu klienta Microsoft Foundry a vytvorenie agenta AI pomocou `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definovanie štruktúrovaných dátových modelov (Plan a TravelPlan) so serializáciou JSON
- Vytvorenie agenta AI so štruktúrovaným výstupom pomocou schémy JSON
- Vykonávanie plánovacích požiadaviek s typovo bezpečnými odpoveďami

## Kľúčové koncepty

### Štruktúrované plánovanie s typovo bezpečnými modelmi

Agent používa triedy C# na definovanie štruktúry plánovacích výstupov:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### Schéma JSON pre štruktúrované výstupy

Agent je nakonfigurovaný tak, aby vracal odpovede zodpovedajúce schéme TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Pokyny pre plánovacieho agenta

Plánovač dostáva pokyny na smerovanie prostredníctvom `ChatOptions.Instructions` a používa ich na priraďovanie čiastkových úloh agentom uvedeným nižšie.

- FlightBooking: Na rezerváciu letov a poskytovanie informácií o letoch
- HotelBooking: Na rezerváciu hotelov a poskytovanie informácií o hoteloch
- CarRental: Na rezerváciu áut a poskytovanie informácií o prenájme áut
- ActivitiesBooking: Na rezerváciu aktivít a poskytovanie informácií o aktivitách
- DestinationInfo: Na poskytovanie informácií o destináciách
- DefaultAgent: Na vybavovanie všeobecných požiadaviek

## Očakávaný výstup

Keď agenta spustíte s požiadavkou na plánovanie cesty, analyzuje požiadavku a vygeneruje štruktúrovaný plán s vhodným priradením úloh špecializovaným agentom vo formáte JSON podľa schémy TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->