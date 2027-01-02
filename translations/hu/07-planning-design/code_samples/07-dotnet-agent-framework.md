# 🎯 Tervezés és tervezési minták a Microsoft Foundry használatával (Responses API) (.NET)

## 📋 Tanulási célok

Ez a jegyzetfüzet bemutatja, hogyan hozhatók létre nagyvállalati szintű tervezési és megvalósítási minták intelligens ügynökök építéséhez a Microsoft Agent Framework használatával .NET-ben, Microsoft Foundryval (Responses API). Megtanulhatod, hogyan hozhatsz létre olyan ügynököket, amelyek összetett problémákat bontanak fel, több lépésből álló megoldásokat terveznek, és kifinomult munkafolyamatokat hajtanak végre a .NET nagyvállalati funkcióival.

## ⚙️ Előfeltételek és beállítás

A mintában szereplő ügynökök folyamaton belül futnak. A modellkövetkeztetéshez a projekt Responses API-ját hívják meg; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérleti funkcióként jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai jelzéseket.

**Fejlesztői környezet:**
- .NET 10 SDK vagy újabb
- Visual Studio .NET 10-támogatással vagy VS Code C# bővítménnyel
- Azure-előfizetés Microsoft Foundry-projekttel és Responses-kompatibilis modelltelepítéssel
- Az Azure CLI — jelentkezz be a következővel: `az login`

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

Vagy használd a dotnet run parancsot:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kódmegvalósítás

A teljes megvalósítás itt érhető el: `07-dotnet-agent-framework.cs`, és bemutatja a következőket:

- Környezeti konfiguráció betöltése a DotNetEnv használatával
- A Microsoft Foundry-ügyfél konfigurálása és AI-ügynök létrehozása a következő használatával: `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Strukturált adatmodellek meghatározása (Plan és TravelPlan) JSON-szerializálással
- AI-ügynök létrehozása strukturált kimenettel, JSON-séma használatával
- Tervezési kérések végrehajtása típusbiztos válaszokkal

## Alapfogalmak

### Strukturált tervezés típusbiztos modellekkel

Az ügynök a C# osztályokkal határozza meg a tervezési kimenetek szerkezetét:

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

Az ügynök úgy van konfigurálva, hogy a TravelPlan sémának megfelelő válaszokat adjon:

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

### A tervező ügynök utasításai

A tervező az útválasztási utasításait a következőn keresztül kapja: `ChatOptions.Instructions` és ezek alapján osztja ki a részfeladatokat az alább felsorolt ügynököknek.

- FlightBooking: Repülőjegyek foglalása és a repülőjáratokkal kapcsolatos információk megadása
- HotelBooking: Szállodák foglalása és a szállodákkal kapcsolatos információk megadása
- CarRental: Autók bérlése és az autóbérléssel kapcsolatos információk megadása
- ActivitiesBooking: Programok foglalása és a programokkal kapcsolatos információk megadása
- DestinationInfo: Úti célokkal kapcsolatos információk megadása
- DefaultAgent: Általános kérések kezelése

## Várható kimenet

Ha utazástervezési kéréssel futtatod az ügynököt, az elemzi a kérést, majd strukturált tervet készít, amely a megfelelő feladatokat specializált ügynökökhöz rendeli, és JSON-formátumban, a TravelPlan sémának megfelelően jeleníti meg az eredményt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->