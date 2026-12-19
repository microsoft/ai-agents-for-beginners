# 🎯 Plánovanie a návrhové vzory s Microsoft Foundry (Responses API) (.NET)

## 📋 Ciele vzdelávania

Tento zápisník predstavuje návrhové vzory a vzory plánovania na podnikovej úrovni na vytváranie inteligentných agentov pomocou Microsoft Agent Framework v prostredí .NET a Microsoft Foundry (Responses API). Naučíte sa vytvárať agentov, ktorí dokážu rozložiť zložité problémy, plánovať viacstupňové riešenia a vykonávať sofistikované pracovné postupy s podnikovými funkciami .NET.

## ⚙️ Požiadavky a nastavenie

Agenti v tejto ukážke bežia v procese. Na odvodenie modelu volajú projektové rozhranie Responses API; nejde o registrované verzie agentov vo Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; ukážky tieto diagnostické hlásenia výslovne povoľujú.

**Vývojové prostredie:**
- Súprava SDK .NET 10 alebo novšia
- Visual Studio s podporou .NET 10 alebo VS Code s C# rozšírením
- Predplatné Azure s projektom Microsoft Foundry a nasadeným modelom podporujúcim Responses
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

Táto lekcia obsahuje implementáciu aplikácie .NET v jednom súbore. Spustíte ju takto:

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

Úplná implementácia je k dispozícii v `07-dotnet-agent-framework.cs`, kde sú predvedené tieto možnosti:

- Načítanie konfigurácie prostredia pomocou DotNetEnv
- Konfigurácia klienta Microsoft Foundry a vytvorenie agenta umelej inteligencie pomocou `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definovanie štruktúrovaných dátových modelov (Plan a TravelPlan) so serializáciou JSON
- Vytvorenie agenta umelej inteligencie so štruktúrovaným výstupom pomocou schémy JSON
- Vykonávanie požiadaviek na plánovanie s typovo bezpečnými odpoveďami

## Kľúčové koncepty

### Štruktúrované plánovanie pomocou typovo bezpečných modelov

Agent používa triedy C# na definovanie štruktúry výstupov plánovania:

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

### Pokyny pre agenta plánovania

Plánovač dostáva pokyny na smerovanie prostredníctvom `ChatOptions.Instructions` a používa ich na prideľovanie čiastkových úloh nižšie uvedeným agentom.

- FlightBooking: Na rezerváciu letov a poskytovanie informácií o letoch
- HotelBooking: Na rezerváciu hotelov a poskytovanie informácií o hoteloch
- CarRental: Na rezerváciu áut a poskytovanie informácií o prenájme automobilov
- ActivitiesBooking: Na rezerváciu aktivít a poskytovanie informácií o aktivitách
- DestinationInfo: Na poskytovanie informácií o destináciách
- DefaultAgent: Na spracovanie všeobecných požiadaviek

## Očakávaný výstup

Keď spustíte agenta so žiadosťou o plánovanie cesty, analyzuje požiadavku a vytvorí štruktúrovaný plán s vhodným pridelením úloh špecializovaným agentom vo formáte JSON, ktorý zodpovedá schéme TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->