# 🎯 Miundo ya Upangaji na Usanifu kwa kutumia Microsoft Foundry (Responses API) (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha miundo ya upangaji na usanifu ya kiwango cha biashara ya kuunda mawakala mahiri kwa kutumia Microsoft Agent Framework katika .NET pamoja na Microsoft Foundry (Responses API). Utajifunza kuunda mawakala wanaoweza kugawa matatizo changamano katika sehemu, kupanga suluhisho za hatua nyingi, na kutekeleza mtiririko changamano wa kazi kwa kutumia vipengele vya .NET vya biashara.

## ⚙️ Mahitaji ya Awali na Usanidi

Mawakala katika mfano huu huendeshwa ndani ya mchakato. Huita Responses API ya mradi kwa ajili ya ukisiaji wa modeli; si matoleo ya mawakala yaliyosajiliwa katika Foundry. Baadhi ya aina za Responses na zana katika vifurushi vya SDK vilivyobandikwa zimewekwa alama kuwa za majaribio; mifano hii hujijumuisha waziwazi ili kupokea uchunguzi huo.

**Mazingira ya Uendelezaji:**
- .NET 10 SDK au matoleo ya juu zaidi
- Visual Studio yenye usaidizi wa .NET 10 au VS Code yenye kiendelezi cha C#
- Usajili wa Azure wenye mradi wa Microsoft Foundry na utumiaji wa modeli unaoweza kutumia Responses
- Azure CLI — ingia kwa kutumia `az login`

**Mategemeo Yanayohitajika:**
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

Somo hili linajumuisha utekelezaji wa .NET Single File App. Ili kuuendesha:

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
- Kusanidi kiteja cha Microsoft Foundry na kuunda wakala wa AI kwa kutumia `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Kufafanua modeli za data zenye muundo (Plan na TravelPlan) kwa kutumia usanifishaji wa JSON
- Kuunda wakala wa AI wenye matokeo yenye muundo kwa kutumia JSON schema
- Kutekeleza maombi ya upangaji kwa majibu salama kwa aina

## Dhana Muhimu

### Upangaji Wenye Muundo kwa Kutumia Modeli Salama kwa Aina

Wakala hutumia madarasa ya C# kufafanua muundo wa matokeo ya upangaji:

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

Wakala husanidiwa ili kurudisha majibu yanayolingana na schema ya TravelPlan:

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

### Maelekezo ya Wakala Mpangaji

Mpangaji hupokea maelekezo yake ya uelekezaji kupitia `ChatOptions.Instructions` na huyatumia kugawa kazi ndogo kwa mawakala walioorodheshwa hapa chini.

- FlightBooking: Kwa kuweka nafasi za safari za ndege na kutoa taarifa za safari hizo
- HotelBooking: Kwa kuweka nafasi za hoteli na kutoa taarifa za hoteli
- CarRental: Kwa kukodisha magari na kutoa taarifa za ukodishaji wa magari
- ActivitiesBooking: Kwa kuweka nafasi za shughuli na kutoa taarifa zake
- DestinationInfo: Kwa kutoa taarifa kuhusu maeneo ya safari
- DefaultAgent: Kwa kushughulikia maombi ya jumla

## Matokeo Yanayotarajiwa

Unapoendesha wakala kwa ombi la kupanga safari, utachanganua ombi hilo na kuunda mpango wenye muundo, ukiwa na ugawaji unaofaa wa kazi kwa mawakala maalumu, uliopangiliwa kama JSON inayofuata schema ya TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->