# 🎯 Microsoft Foundry (Responses API) (.NET) सँग योजना तथा डिजाइन प्रतिमानहरू

## 📋 सिकाइका उद्देश्यहरू

यो नोटबुकले Microsoft Foundry (Responses API) सँग .NET मा Microsoft Agent Framework प्रयोग गरेर बुद्धिमान एजेन्टहरू निर्माण गर्नका लागि इन्टरप्राइज-स्तरका योजना तथा डिजाइन प्रतिमानहरू प्रदर्शन गर्छ। जटिल समस्याहरूलाई विघटन गर्न, बहु-चरणीय समाधानहरूको योजना बनाउन र .NET का इन्टरप्राइज सुविधाहरू प्रयोग गरेर परिष्कृत कार्यप्रवाहहरू कार्यान्वयन गर्न सक्ने एजेन्टहरू सिर्जना गर्न तपाईंले सिक्नुहुनेछ।

## ⚙️ पूर्वापेक्षाहरू र सेटअप

यस नमुनाका एजेन्टहरू प्रक्रियाभित्र चल्छन्। तिनीहरूले मोडेल इन्फरेन्सका लागि परियोजनाको Responses API कल गर्छन्; तिनीहरू Foundry मा दर्ता गरिएका एजेन्ट संस्करणहरू होइनन्। पिन गरिएका SDK प्याकेजहरूले Responses र tool का केही प्रकारहरूलाई प्रयोगात्मक भनेर चिनाउँछन्; उदाहरणहरूले ती डायग्नोस्टिक्समा स्पष्ट रूपमा सहमति जनाउँछन्।

**विकास वातावरण:**
- .NET 10 SDK वा सोभन्दा माथि
- .NET 10 समर्थन भएको Visual Studio वा C# एक्सटेन्सनसहितको VS Code
- Microsoft Foundry परियोजना र Responses-सक्षम मोडेल डिप्लोयमेन्ट भएको Azure सदस्यता
- Azure CLI — `az login` प्रयोग गरेर साइन इन गर्नुहोस्

**आवश्यक निर्भरताहरू:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**वातावरण कन्फिगरेसन (.env फाइल):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## कोड चलाउने

यस पाठमा .NET Single File App कार्यान्वयन समावेश छ। यसलाई चलाउन:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

वा dotnet run आदेश प्रयोग गर्नुहोस्:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## कोड कार्यान्वयन

पूर्ण कार्यान्वयन `07-dotnet-agent-framework.cs` मा उपलब्ध छ, जसले यी कुराहरू प्रदर्शन गर्छ:

- DotNetEnv प्रयोग गरेर वातावरण कन्फिगरेसन लोड गर्ने
- Microsoft Foundry क्लाइन्ट कन्फिगर गर्ने र `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` प्रयोग गरेर AI एजेन्ट सिर्जना गर्ने
- JSON क्रमबद्धतासहित संरचित डेटा मोडेलहरू (Plan र TravelPlan) परिभाषित गर्ने
- JSON स्किमासहित संरचित आउटपुट प्रयोग गरेर AI एजेन्ट सिर्जना गर्ने
- प्रकार-सुरक्षित प्रतिक्रियाहरूसहित योजना अनुरोधहरू कार्यान्वयन गर्ने

## मुख्य अवधारणाहरू

### प्रकार-सुरक्षित मोडेलहरूसहित संरचित योजना

एजेन्टले योजना आउटपुटहरूको संरचना परिभाषित गर्न C# क्लासहरू प्रयोग गर्छ:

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

### संरचित आउटपुटका लागि JSON स्किमा

TravelPlan स्किमासँग मेल खाने प्रतिक्रियाहरू फर्काउने गरी एजेन्ट कन्फिगर गरिएको छ:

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

### योजना एजेन्टका निर्देशनहरू

योजनाकारले आफ्ना राउटिङ निर्देशनहरू `ChatOptions.Instructions` मार्फत प्राप्त गर्छ र तल सूचीबद्ध एजेन्टहरूलाई उपकार्यहरू तोक्न तिनको प्रयोग गर्छ।

- FlightBooking: उडान बुक गर्न र उडानसम्बन्धी जानकारी प्रदान गर्न
- HotelBooking: होटल बुक गर्न र होटलसम्बन्धी जानकारी प्रदान गर्न
- CarRental: कार बुक गर्न र कार भाडासम्बन्धी जानकारी प्रदान गर्न
- ActivitiesBooking: गतिविधिहरू बुक गर्न र गतिविधिसम्बन्धी जानकारी प्रदान गर्न
- DestinationInfo: गन्तव्यहरूबारे जानकारी प्रदान गर्न
- DefaultAgent: सामान्य अनुरोधहरू सम्हाल्न

## अपेक्षित आउटपुट

यात्रा योजना अनुरोधसहित एजेन्ट चलाउँदा, यसले अनुरोधको विश्लेषण गर्नेछ र TravelPlan स्किमासँग मिल्ने JSON को रूपमा स्वरूपित, विशेषीकृत एजेन्टहरूलाई उपयुक्त कार्यहरू तोकिएको संरचित योजना तयार गर्नेछ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->