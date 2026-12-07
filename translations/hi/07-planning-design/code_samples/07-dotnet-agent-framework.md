# 🎯 Microsoft Foundry (Responses API) (.NET) के साथ योजना और डिज़ाइन पैटर्न

## 📋 सीखने के उद्देश्य

यह नोटबुक Microsoft Foundry (Responses API) के साथ .NET में Microsoft Agent Framework का उपयोग करके बुद्धिमान एजेंट बनाने के लिए एंटरप्राइज़-स्तरीय योजना और डिज़ाइन पैटर्न प्रदर्शित करती है। आप सीखेंगे कि ऐसे एजेंट कैसे बनाएँ जो जटिल समस्याओं को उप-समस्याओं में बाँट सकें, कई चरणों वाले समाधान की योजना बना सकें और .NET की एंटरप्राइज़ सुविधाओं के साथ परिष्कृत वर्कफ़्लो निष्पादित कर सकें।

## ⚙️ पूर्वापेक्षाएँ और सेटअप

इस नमूने के एजेंट प्रक्रिया के भीतर चलते हैं। वे मॉडल इन्फ़रेंस के लिए प्रोजेक्ट Responses API को कॉल करते हैं; वे Foundry में पंजीकृत एजेंट संस्करण नहीं हैं। पिन किए गए SDK पैकेज में Responses और टूल के कुछ प्रकार प्रयोगात्मक के रूप में चिह्नित हैं; उदाहरण उन डायग्नोस्टिक्स के लिए स्पष्ट रूप से ऑप्ट इन करते हैं।

**विकास परिवेश:**
- .NET 10 SDK या उच्चतर
- .NET 10 समर्थन वाला Visual Studio या C# एक्सटेंशन वाला VS Code
- Microsoft Foundry प्रोजेक्ट और Responses-सक्षम मॉडल डिप्लॉयमेंट वाली Azure सदस्यता
- Azure CLI — `az login` के साथ साइन इन करें

**आवश्यक निर्भरताएँ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**पर्यावरण कॉन्फ़िगरेशन (.env फ़ाइल):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## कोड चलाना

इस पाठ में .NET Single File App कार्यान्वयन शामिल है। इसे चलाने के लिए:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

या dotnet run कमांड का उपयोग करें:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## कोड कार्यान्वयन

पूरा कार्यान्वयन `07-dotnet-agent-framework.cs` में उपलब्ध है, जो ये चीज़ें प्रदर्शित करता है:

- DotNetEnv के साथ पर्यावरण कॉन्फ़िगरेशन लोड करना
- Microsoft Foundry क्लाइंट कॉन्फ़िगर करना और `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` का उपयोग करके AI एजेंट बनाना
- JSON सीरियलाइज़ेशन के साथ संरचित डेटा मॉडल (Plan और TravelPlan) परिभाषित करना
- JSON स्कीमा का उपयोग करके संरचित आउटपुट वाला AI एजेंट बनाना
- प्रकार-सुरक्षित प्रतिक्रियाओं के साथ योजना अनुरोध निष्पादित करना

## मुख्य अवधारणाएँ

### प्रकार-सुरक्षित मॉडल के साथ संरचित योजना

एजेंट योजना आउटपुट की संरचना परिभाषित करने के लिए C# क्लास का उपयोग करता है:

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

### संरचित आउटपुट के लिए JSON स्कीमा

एजेंट को TravelPlan स्कीमा से मेल खाने वाली प्रतिक्रियाएँ लौटाने के लिए कॉन्फ़िगर किया गया है:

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

### योजना एजेंट के निर्देश

योजनाकार को अपने रूटिंग निर्देश `ChatOptions.Instructions` के माध्यम से मिलते हैं और उनका उपयोग नीचे सूचीबद्ध एजेंटों को उप-कार्य सौंपने के लिए करता है।

- FlightBooking: उड़ानें बुक करने और उड़ान संबंधी जानकारी देने के लिए
- HotelBooking: होटल बुक करने और होटल संबंधी जानकारी देने के लिए
- CarRental: कारें बुक करने और कार किराये संबंधी जानकारी देने के लिए
- ActivitiesBooking: गतिविधियाँ बुक करने और गतिविधि संबंधी जानकारी देने के लिए
- DestinationInfo: गंतव्यों के बारे में जानकारी देने के लिए
- DefaultAgent: सामान्य अनुरोधों को संभालने के लिए

## अपेक्षित आउटपुट

जब आप यात्रा-योजना संबंधी अनुरोध के साथ एजेंट चलाएँगे, तो यह अनुरोध का विश्लेषण करेगा और विशेष एजेंटों को उपयुक्त कार्य सौंपते हुए एक संरचित योजना तैयार करेगा। यह योजना TravelPlan स्कीमा के अनुरूप JSON के रूप में होगी।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->