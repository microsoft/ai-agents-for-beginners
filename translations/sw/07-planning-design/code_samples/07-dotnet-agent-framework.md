# 🎯 Mipango & Mifumo ya Ubunifu na Azure OpenAI (API za Majibu) (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha mifumo ya mipango na ubunifu ya kiwango cha biashara kwa kujenga mawakala wa akili kwa kutumia Microsoft Agent Framework katika .NET na Azure OpenAI (API za Majibu). Utajifunza kuunda mawakala wanaoweza kugawanya matatizo magumu, kupanga suluhisho zenye hatua nyingi, na kutekeleza michakato ya hali ya juu kwa kutumia vipengele vya biashara vya .NET.

## ⚙️ Mahitaji & Usanidi

**Mazingira ya Maendeleo:**
- .NET 9.0 SDK au zaidi
- Visual Studio 2022 au VS Code na kuongeza ya C#
- Usajili wa Azure wenye rasilimali ya Azure OpenAI na usambazaji wa mfano
- Azure CLI — ingia kwa kutumia `az login`

**Mategemeo Yanayohitajika:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Usanidi wa Mazingira (faili la .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Kuendesha Msimbo

Somo hili linajumuisha utekelezaji wa Programu Moja ya Faili ya .NET. Ili kuendesha:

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

Utekelezaji kamili upo ndani ya `07-dotnet-agent-framework.cs`, unaoonyesha:

- Kupakia usanidi wa mazingira kwa kutumia DotNetEnv
- Kusanidi mteja wa Azure OpenAI na kuunda wakala wa AI kwa kutumia `GetChatClient().AsAIAgent()`
- Kufafanua modeli za data zenye muundo (`Plan` na `TravelPlan`) kwa ajili ya kubadilisha data kuwa JSON
- Kuunda wakala wa AI mwenye matokeo yaliyopangwa kwa kutumia schema ya JSON
- Kutekeleza maombi ya mipango kwa majibu salama kwa aina

## Misingi Muhimu

### Upangaji wenye muundo kwa kutumia modeli zenye uhakika wa aina za data

Wakala hutumia darasa za C# kufafanua muundo wa matokeo ya mipango:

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

### Schema ya JSON kwa Matokeo Yaliyopangwa

Wakala amesanidiwa kurudisha majibu yanayolingana na schema ya TravelPlan:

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

### Maelekezo kwa Wakala wa Mipango

Mpango hupokea maelekezo yake ya mwelekeo kupitia `ChatOptions.Instructions` na huvitumia kugawa kazi ndogo kwa mawakala waliotajwa hapa chini.

- KuwekaNdege: Kwa kuweka ndege na kutoa taarifa za ndege
- KuwekaHotel: Kwa kuweka hoteli na kutoa taarifa za hoteli
- KukodishaGari: Kwa kukodisha magari na kutoa taarifa za ukodishaji gari
- KuwekaShughuli: Kwa kuweka shughuli na kutoa taarifa za shughuli
- TaarifaYaMahali: Kwa kutoa taarifa kuhusu maeneo
- WakalaMsingi: Kwa kushughulikia maombi ya jumla

## Matokeo Yanayotarajiwa

Unapomlisha wakala ombi la kupanga safari, atachambua ombi na kuzalisha mpango uliopangwa wenye mgawanyo sahihi wa kazi kwa mawakala maalum, umewekwa katika muundo wa JSON unaolingana na schema ya TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->