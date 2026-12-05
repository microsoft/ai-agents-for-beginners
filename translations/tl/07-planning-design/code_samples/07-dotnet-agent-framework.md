# 🎯 Mga Pattern sa Pagpaplano at Disenyo gamit ang Azure OpenAI (Responses API) (.NET)

## 📋 Mga Layunin sa Pagkatuto

Ipinapakita ng notebook na ito ang mga enterprise-grade na pattern sa pagpaplano at disenyo para sa paggawa ng matatalinong mga ahente gamit ang Microsoft Agent Framework sa .NET kasama ang Azure OpenAI (Responses API). Matututuhan mong gumawa ng mga ahente na kayang hatiin ang komplikadong mga problema, magplano ng mga multi-step na solusyon, at magsagawa ng masalimuot na mga workflow gamit ang mga enterprise na tampok ng .NET.

## ⚙️ Mga Kinakailangan at Setup

**Kapaligid sa Pag-develop:**
- .NET 9.0 SDK o mas mataas pa
- Visual Studio 2022 o VS Code na may C# extension
- Isang Azure subscription na may Azure OpenAI resource at model deployment
- Ang Azure CLI — mag-sign in gamit ang `az login`

**Mga Kailangan na Dependencies:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Konfigurasyon ng Kapaligiran (file na .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Pagpapatakbo ng Code

Kasama sa leksyong ito ang isang .NET Single File App na implementasyon. Para patakbuhin ito:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

O gamitin ang dotnet run na utos:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementasyon ng Code

Ang buong implementasyon ay makikita sa `07-dotnet-agent-framework.cs`, na nagpapakita ng:

- Paglo-load ng konfigurasyon ng kapaligiran gamit ang DotNetEnv
- Pag-configure ng Azure OpenAI client at paggawa ng AI agent gamit ang `GetChatClient().AsAIAgent()`
- Pagde-define ng mga istrukturadong data models (Plan at TravelPlan) gamit ang JSON serialization
- Paglikha ng AI agent na may istrukturadong output gamit ang JSON schema
- Pagsasagawa ng mga kahilingan sa pagpaplano na may type-safe na mga tugon

## Mga Pangunahing Konsepto

### Istrukturadong Pagpaplano gamit ang Type-Safe na mga Modelo

Ginagamit ng ahente ang mga klase ng C# para tukuyin ang istruktura ng mga output ng pagpaplano:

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

### JSON Schema para sa Istrukturadong mga Output

Nakakonfigura ang ahente para magbalik ng mga tugon na tumutugma sa TravelPlan schema:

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

### Mga Instruksyon para sa Planning Agent

Tinatanggap ng planner ang mga ruta nitong instruksyon sa pamamagitan ng `ChatOptions.Instructions` at ginagamit ito para magtalaga ng mga subtasks sa mga nakalistang ahente sa ibaba.

- FlightBooking: Para sa pag-book ng mga flight at pagbibigay ng impormasyon tungkol sa flight
- HotelBooking: Para sa pag-book ng mga hotel at pagbibigay ng impormasyon tungkol sa hotel
- CarRental: Para sa pag-book ng mga sasakyan at pagbibigay ng impormasyon tungkol sa pag-upa ng sasakyan
- ActivitiesBooking: Para sa pag-book ng mga aktibidad at pagbibigay ng impormasyon tungkol sa aktibidad
- DestinationInfo: Para sa pagbibigay ng impormasyon tungkol sa mga destinasyon
- DefaultAgent: Para sa paghawak ng pangkalahatang mga kahilingan

## Inaasahang Output

Kapag pinatakbo mo ang ahente gamit ang isang kahilingan sa pagpaplano ng paglalakbay, ito ay susuriin ang kahilingan at gagawa ng istrukturadong plano na may angkop na pagtatalaga ng mga gawain sa mga espesyalisadong ahente, na nakasaayos bilang JSON na sumusunod sa TravelPlan schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->