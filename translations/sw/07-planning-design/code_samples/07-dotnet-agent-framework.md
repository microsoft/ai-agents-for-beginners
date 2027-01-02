# 🎯 Mifumo ya Upangaji na Usanifu kwa kutumia Microsoft Foundry (Responses API) (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha mifumo ya upangaji na usanifu ya kiwango cha biashara ya kuunda maajenti mahiri kwa kutumia Microsoft Agent Framework katika .NET pamoja na Microsoft Foundry (Responses API). Utajifunza kuunda maajenti wanaoweza kugawa matatizo changamano katika sehemu ndogo, kupanga suluhu za hatua nyingi na kutekeleza mitiririko ya kazi ya hali ya juu kwa kutumia vipengele vya biashara vya .NET.

## ⚙️ Mahitaji ya Awali na Usanidi

Maajenti katika sampuli hii huendeshwa ndani ya mchakato. Hupiga simu kwenye Responses API ya mradi kwa ajili ya makisio ya modeli; hawajasajiliwa kama matoleo ya maajenti katika Foundry. Baadhi ya aina za Responses na zana katika vifurushi vya SDK vilivyofungwa kwenye matoleo maalum zimetajwa kuwa za majaribio; mifano hii huruhusu maonyo hayo waziwazi.

**Mazingira ya Utengenezaji:**
- SDK ya .NET 10 au toleo jipya zaidi
- Visual Studio inayotumia .NET 10 au VS Code yenye C# kiendelezi
- Usajili wa Azure wenye mradi wa Microsoft Foundry na uwekaji wa modeli unaotumia Responses
- Azure CLI — ingia kwa kutumia `az login`

**Mategemezi Yanayohitajika:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Usanidi wa Mazingira (faili ya .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kuendesha Msimbo

Somo hili linajumuisha utekelezaji wa .NET Single File App. Ili kuliendesha:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Au tumia amri ya dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Utekelezaji wa Msimbo

Utekelezaji kamili unapatikana katika `07-dotnet-agent-framework.cs`, unaoonyesha:

- Kupakia usanidi wa mazingira kwa kutumia DotNetEnv
- Kusanidi mteja wa Microsoft Foundry na kuunda ajenti wa AI kwa kutumia `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Kufafanua modeli za data zenye muundo (Plan na TravelPlan) kwa userialishaji wa JSON
- Kuunda ajenti wa AI wenye matokeo yenye muundo kwa kutumia JSON schema
- Kutekeleza maombi ya upangaji kwa majibu salama kwa aina

## Dhana Muhimu

### Upangaji Wenye Muundo kwa kutumia Modeli Salama kwa Aina

Ajenti hutumia C# madarasa kufafanua muundo wa matokeo ya upangaji:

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

### JSON Schema kwa Matokeo Yenye Muundo

Ajenti husanidiwa ili kurudisha majibu yanayolingana na schema ya TravelPlan:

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

### Maelekezo ya Ajenti wa Upangaji

Mpangaji hupokea maelekezo yake ya uelekezaji kupitia `ChatOptions.Instructions` na huyatumia kugawa kazi ndogo kwa maajenti walioorodheshwa hapa chini.

- FlightBooking: Kwa kuhifadhi safari za ndege na kutoa taarifa za ndege
- HotelBooking: Kwa kuhifadhi hoteli na kutoa taarifa za hoteli
- CarRental: Kwa kukodisha magari na kutoa taarifa za ukodishaji wa magari
- ActivitiesBooking: Kwa kuhifadhi shughuli na kutoa taarifa zake
- DestinationInfo: Kwa kutoa taarifa kuhusu maeneo ya kusafiri
- DefaultAgent: Kwa kushughulikia maombi ya jumla

## Matokeo Yanayotarajiwa

Unapoendesha ajenti kwa ombi la kupanga safari, utachanganua ombi hilo na kuunda mpango wenye muundo na ugawaji unaofaa wa kazi kwa maajenti maalumu, uliopangiliwa kama JSON inayofuata schema ya TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->