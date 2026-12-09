# 🎯 Tervezés és tervezési minták a Microsoft Foundryval (Responses API) (.NET)

## 📋 Tanulási célok

Ez a jegyzetfüzet bemutatja, hogyan hozhatók létre vállalati szintű tervezési és tervezésiminta-megoldások intelligens ügynökök készítéséhez a Microsoft Agent Framework és a .NET használatával, Microsoft Foundry-környezetben (Responses API). Megtanulhat olyan ügynököket létrehozni, amelyek képesek összetett problémákat részekre bontani, többlépéses megoldásokat megtervezni, és kifinomult munkafolyamatokat végrehajtani a .NET vállalati funkcióival.

## ⚙️ Előfeltételek és beállítás

A mintában szereplő ügynökök a folyamaton belül futnak. A modellkövetkeztetéshez a projekt Responses API-ját hívják; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletinek jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai jelzéseket.

**Fejlesztői környezet:**
- .NET 10 SDK vagy újabb
- Visual Studio .NET 10-támogatással vagy VS Code C# bővítmény
- Azure-előfizetés Microsoft Foundry-projekttel és Responses-kompatibilis modelltelepítéssel
- Az Azure CLI — jelentkezzen be a következővel: `az login`

**Szükséges függőségek:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Környezeti konfiguráció (.env fájl):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## A kód futtatása

Ez a lecke egy .NET Single File App-megvalósítást tartalmaz. A futtatásához:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Vagy használja a dotnet run parancsot:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kódmegvalósítás

A teljes megvalósítás itt található: `07-dotnet-agent-framework.cs`, amely a következőket mutatja be:

- Környezeti konfiguráció betöltése a DotNetEnv használatával
- A Microsoft Foundry-ügyfél konfigurálása és AI-ügynök létrehozása a következő használatával: `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Strukturált adatmodellek meghatározása (Plan és TravelPlan) JSON-szerializálással
- Strukturált kimenetű AI-ügynök létrehozása JSON-séma használatával
- Tervezési kérések végrehajtása típusbiztos válaszokkal

## Alapfogalmak

### Strukturált tervezés típusbiztos modellekkel

Az ügynök a C# osztályokat használja a tervezési kimenetek szerkezetének meghatározására:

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

### JSON-séma strukturált kimenetekhez

Az ügynök úgy van konfigurálva, hogy a TravelPlan sémának megfelelő válaszokat adjon vissza:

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

### A tervezőügynök utasításai

A tervező az útválasztási utasításait a következőn keresztül kapja: `ChatOptions.Instructions` és ezek alapján osztja ki a részfeladatokat az alább felsorolt ügynököknek.

- FlightBooking: Repülőjegyek foglalása és a repülőjáratokkal kapcsolatos információk megadása
- HotelBooking: Szállodák foglalása és a szállodákkal kapcsolatos információk megadása
- CarRental: Autók foglalása és az autóbérléssel kapcsolatos információk megadása
- ActivitiesBooking: Programok foglalása és a programokkal kapcsolatos információk megadása
- DestinationInfo: Információk nyújtása az úti célokról
- DefaultAgent: Általános kérések kezelése

## Várható kimenet

Ha az ügynököt egy utazástervezési kéréssel futtatja, elemzi a kérést, majd strukturált tervet készít, amely a feladatokat a megfelelő specializált ügynökökhöz rendeli, és a TravelPlan sémának megfelelő JSON-formátumban adja vissza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->