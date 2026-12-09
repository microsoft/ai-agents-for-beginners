# 🎯 Mga Pattern sa Pagpaplano at Disenyo gamit ang Microsoft Foundry (Responses API) (.NET)

## 📋 Mga Layunin sa Pagkatuto

Ipinapakita ng notebook na ito ang mga pattern sa pagpaplano at disenyo na pang-enterprise para sa pagbuo ng mga matatalinong ahente gamit ang Microsoft Agent Framework sa .NET at Microsoft Foundry (Responses API). Matututuhan mong gumawa ng mga ahenteng kayang maghati-hati ng mga kumplikadong problema, magplano ng mga solusyong may maraming hakbang, at magsagawa ng mga sopistikadong workflow gamit ang mga enterprise feature ng .NET.

## ⚙️ Mga Kinakailangan at Pag-setup

Tumatakbo ang mga ahente sa sample na ito sa loob ng proseso. Tinatawag nila ang project Responses API para sa inference ng modelo; hindi sila mga bersyon ng ahenteng nakarehistro sa Foundry. Minamarkahan ng mga naka-pin na SDK package na eksperimental ang ilang uri ng Responses at tool; tahasang nag-o-opt in ang mga halimbawa sa mga diagnostic na iyon.

**Kapaligiran sa Pag-develop:**
- .NET 10 SDK o mas bago
- Visual Studio na may suporta sa .NET 10 o VS Code na may C# extension
- Isang Azure subscription na may Microsoft Foundry project at deployment ng modelong may suporta sa Responses
- Ang Azure CLI — mag-sign in gamit ang `az login`

**Mga Kinakailangang Dependency:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuration ng Kapaligiran (.env file):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Pagpapatakbo ng Code

May implementasyong .NET Single File App ang araling ito. Para patakbuhin ito:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

O gamitin ang dotnet run command:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementasyon ng Code

Makikita ang kumpletong implementasyon sa `07-dotnet-agent-framework.cs`, na nagpapakita ng:

- Paglo-load ng configuration ng kapaligiran gamit ang DotNetEnv
- Pag-configure sa Microsoft Foundry client at paggawa ng AI agent gamit ang `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Pagtukoy sa mga modelo ng structured data (Plan at TravelPlan) gamit ang JSON serialization
- Paggawa ng AI agent na may structured output gamit ang JSON schema
- Pagsasagawa ng mga kahilingan sa pagpaplano gamit ang mga type-safe na tugon

## Mga Pangunahing Konsepto

### Structured na Pagpaplano gamit ang mga Type-Safe na Modelo

Gumagamit ang ahente ng mga C# class para tukuyin ang istruktura ng mga output sa pagpaplano:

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

### JSON Schema para sa mga Structured na Output

Naka-configure ang ahente na magbalik ng mga tugong tumutugma sa TravelPlan schema:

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

### Mga Tagubilin para sa Ahente sa Pagpaplano

Natatanggap ng planner ang mga tagubilin nito sa pagruruta sa pamamagitan ng `ChatOptions.Instructions` at ginagamit ang mga ito para magtalaga ng mga subtask sa mga ahenteng nakalista sa ibaba.

- FlightBooking: Para sa pag-book ng mga flight at pagbibigay ng impormasyon tungkol sa flight
- HotelBooking: Para sa pag-book ng mga hotel at pagbibigay ng impormasyon tungkol sa hotel
- CarRental: Para sa pag-book ng mga sasakyan at pagbibigay ng impormasyon tungkol sa pag-upa ng kotse
- ActivitiesBooking: Para sa pag-book ng mga aktibidad at pagbibigay ng impormasyon tungkol sa mga aktibidad
- DestinationInfo: Para sa pagbibigay ng impormasyon tungkol sa mga destinasyon
- DefaultAgent: Para sa paghawak ng mga pangkalahatang kahilingan

## Inaasahang Output

Kapag pinatakbo mo ang ahente gamit ang kahilingan sa pagpaplano ng paglalakbay, susuriin nito ang kahilingan at bubuo ng structured na plano na may mga angkop na pagtatalaga ng gawain sa mga espesyalisadong ahente, na naka-format bilang JSON na sumusunod sa TravelPlan schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->