# 🎯 Tervezés és tervezési minták Azure OpenAI-val (Responses API) (.NET)

## 📋 Tanulási célok

Ez a jegyzetfüzet vállalati szintű tervezési és tervezési mintákat mutat be intelligens ügynökök építéséhez a Microsoft Agent Framework használatával .NET-ben az Azure OpenAI-val (Responses API). Megtanulod, hogyan hozz létre olyan ügynököket, amelyek képesek összetett problémákat lebontani, több lépéses megoldásokat tervezni, és kifinomult munkafolyamatokat végrehajtani .NET vállalati funkcióival.

## ⚙️ Előfeltételek és beállítás

**Fejlesztői környezet:**
- .NET 9.0 SDK vagy magasabb verzió
- Visual Studio 2022 vagy VS Code C# kiterjesztéssel
- Egy Azure előfizetés Azure OpenAI erőforrással és modell telepítéssel
- Azure CLI — jelentkezz be `az login`

**Szükséges függőségek:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Környezeti beállítás (.env fájl):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## A kód futtatása

Ez a lecke egy .NET Single File App megvalósítást tartalmaz. A futtatáshoz:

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

## Kód megvalósítása

A teljes megvalósítás elérhető `07-dotnet-agent-framework.cs`, amely bemutatja:

- A környezeti konfiguráció betöltése DotNetEnv használatával
- Az Azure OpenAI kliens konfigurálása és AI ügynök létrehozása `GetChatClient().AsAIAgent()` használatával
- Strukturált adatmodellek (Plan és TravelPlan) definiálása JSON sorosítással
- AI ügynök létrehozása strukturált kimenettel JSON séma szerint
- Tervezési kérelmek végrehajtása típusbiztos válaszokkal

## Kulcsfogalmak

### Strukturált tervezés típusbiztos modellekkel

Az ügynök C# osztályokat használ a tervezési kimenetek szerkezetének meghatározására:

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

### JSON séma a strukturált kimenetekhez

Az ügynök úgy van konfigurálva, hogy a TravelPlan sémának megfelelő válaszokat adjon:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Tervező ügynök utasításai

A tervező az `ChatOptions.Instructions` segítségével kapja meg a feladatirányítási utasításokat, és ezeket felhasználva osztja ki az alábbi ügynököknek a részfeladatokat.

- FlightBooking: Repülőjegy foglaláshoz és repülési információk szolgáltatásához
- HotelBooking: Szállásfoglaláshoz és szállásinformációk nyújtásához
- CarRental: Autóbérléshez és autókölcsönző információkhoz
- ActivitiesBooking: Programfoglaláshoz és programinformációkhoz
- DestinationInfo: Úti célokról tájékoztatás
- DefaultAgent: Általános kérések kezeléséhez

## Várt kimenet

Amikor egy utazási tervezési kéréssel futtatod az ügynököt, az elemezni fogja a kérést, és egy strukturált tervet generál a megfelelő feladatkiosztásokkal a speciális ügynökök számára, JSON formátumban, amely megfelel a TravelPlan sémának.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->