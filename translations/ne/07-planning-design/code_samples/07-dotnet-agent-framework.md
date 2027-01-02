# 🎯 Microsoft Foundry मार्फत योजना र डिजाइन ढाँचाहरू (Responses API) (.NET)

## 📋 सिकाइका उद्देश्यहरू

यस नोटबुकले Microsoft Foundry मा .NET प्रयोग गरी Microsoft Agent Framework मार्फत बुद्धिमान एजेन्टहरू निर्माण गर्नका लागि उद्यमस्तरका योजना र डिजाइन ढाँचाहरू प्रदर्शन गर्छ (Responses API)। तपाईंले जटिल समस्याहरूलाई विभाजन गर्न, बहु-चरणीय समाधानहरूको योजना बनाउन र .NET का उद्यम सुविधाहरूसहित परिष्कृत कार्यप्रवाहहरू कार्यान्वयन गर्न सक्ने एजेन्टहरू सिर्जना गर्न सिक्नुहुनेछ।

## ⚙️ पूर्वापेक्षाहरू र सेटअप

यस नमुनाका एजेन्टहरू प्रक्रियाभित्र चल्छन्। तिनले मोडेल अनुमानका लागि परियोजनाको Responses API कल गर्छन्; तिनीहरू Foundry मा दर्ता गरिएका एजेन्ट संस्करण होइनन्। पिन गरिएका SDK प्याकेजहरूले केही Responses र tool प्रकारहरूलाई प्रयोगात्मक भनेर चिनाउँछन्; उदाहरणहरूले ती डायग्नोस्टिक्समा स्पष्ट रूपमा सहमति जनाउँछन्।

**विकास वातावरण:**
- .NET 10 SDK वा सोभन्दा माथिको संस्करण
- .NET 10 समर्थन भएको Visual Studio वा C सहितको VS Code# एक्सटेन्सन
- Microsoft Foundry परियोजना र Responses-सक्षम मोडेल डिप्लोयमेन्ट भएको Azure सदस्यता
- Azure CLI — यसमार्फत साइन इन गर्नुहोस् `az login`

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

पूर्ण कार्यान्वयन यहाँ उपलब्ध छ `07-dotnet-agent-framework.cs`; यसले निम्न कुराहरू प्रदर्शन गर्छ:

- DotNetEnv प्रयोग गरी वातावरण कन्फिगरेसन लोड गर्ने
- Microsoft Foundry क्लाइन्ट कन्फिगर गर्ने र यसलाई प्रयोग गरी AI एजेन्ट सिर्जना गर्ने `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- संरचित डेटा मोडेलहरू परिभाषित गर्ने (Plan र TravelPlan) JSON सिरियलाइजेसनसहित
- JSON schema प्रयोग गरी संरचित आउटपुट दिने AI एजेन्ट सिर्जना गर्ने
- टाइप-सुरक्षित प्रतिक्रियाहरूसहित योजना अनुरोधहरू कार्यान्वयन गर्ने

## मुख्य अवधारणाहरू

### टाइप-सुरक्षित मोडेलहरूसहित संरचित योजना

एजेन्टले C# # कक्षाहरू प्रयोग गरी योजना आउटपुटहरूको संरचना परिभाषित गर्छ:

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

### संरचित आउटपुटका लागि JSON Schema

एजेन्टलाई TravelPlan schema सँग मेल खाने प्रतिक्रियाहरू फर्काउने गरी कन्फिगर गरिएको छ:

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

योजनाकारले आफ्ना रुटिङ निर्देशनहरू यहाँबाट प्राप्त गर्छ `ChatOptions.Instructions` र तिनलाई तल सूचीबद्ध एजेन्टहरूलाई उपकार्यहरू सुम्पन प्रयोग गर्छ।

- FlightBooking: उडान बुक गर्न र उडानसम्बन्धी जानकारी दिन
- HotelBooking: होटेल बुक गर्न र होटेलसम्बन्धी जानकारी दिन
- CarRental: गाडी बुक गर्न र गाडी भाडासम्बन्धी जानकारी दिन
- ActivitiesBooking: गतिविधिहरू बुक गर्न र गतिविधिसम्बन्धी जानकारी दिन
- DestinationInfo: गन्तव्यहरूबारे जानकारी दिन
- DefaultAgent: सामान्य अनुरोधहरू सम्हाल्न

## अपेक्षित आउटपुट

यात्रा योजना अनुरोधसहित एजेन्ट चलाउँदा, यसले अनुरोधको विश्लेषण गर्नेछ र विशेषीकृत एजेन्टहरूलाई उपयुक्त कार्यहरू सुम्पिएको संरचित योजना तयार गर्नेछ। यो TravelPlan schema अनुरूप JSON ढाँचामा हुनेछ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->