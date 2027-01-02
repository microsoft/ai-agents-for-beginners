# 🎯 Microsoft Foundry के साथ योजना और डिज़ाइन पैटर्न (Responses API) (.NET)

## 📋 सीखने के उद्देश्य

यह नोटबुक Microsoft Foundry के साथ .NET में Microsoft Agent Framework का उपयोग करके बुद्धिमान एजेंट बनाने के लिए एंटरप्राइज़-स्तर की योजना और डिज़ाइन पैटर्न दिखाती है (Responses API). आप सीखेंगे कि ऐसे एजेंट कैसे बनाएँ जो जटिल समस्याओं को छोटे भागों में बाँट सकें, कई चरणों वाले समाधान की योजना बना सकें और .NET की एंटरप्राइज़ सुविधाओं के साथ परिष्कृत वर्कफ़्लो निष्पादित कर सकें।

## ⚙️ आवश्यकताएँ और सेटअप

इस नमूने के एजेंट प्रक्रिया के भीतर चलते हैं। वे मॉडल इन्फ़रेंस के लिए प्रोजेक्ट Responses API को कॉल करते हैं; वे Foundry में पंजीकृत एजेंट संस्करण नहीं हैं। पिन किए गए SDK पैकेज में कुछ Responses और टूल प्रकारों को प्रायोगिक चिह्नित किया गया है; उदाहरण इन डायग्नोस्टिक्स को स्पष्ट रूप से स्वीकार करते हैं।

**विकास परिवेश:**
- .NET 10 SDK या उससे नया
- .NET 10 समर्थन वाला Visual Studio या C# एक्सटेंशन
- Microsoft Foundry प्रोजेक्ट और Responses-सक्षम मॉडल परिनियोजन वाली Azure सदस्यता
- Azure CLI — इससे साइन इन करें `az login`

**आवश्यक निर्भरताएँ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**परिवेश कॉन्फ़िगरेशन (.env फ़ाइल):**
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

पूरा कार्यान्वयन यहाँ उपलब्ध है `07-dotnet-agent-framework.cs`, जो ये चीज़ें दिखाता है:

- DotNetEnv के साथ परिवेश कॉन्फ़िगरेशन लोड करना
- Microsoft Foundry क्लाइंट कॉन्फ़िगर करना और इसका उपयोग करके AI एजेंट बनाना `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- संरचित डेटा मॉडल परिभाषित करना (Plan और TravelPlan) JSON सीरियलाइज़ेशन के साथ
- JSON स्कीमा का उपयोग करके संरचित आउटपुट वाला AI एजेंट बनाना
- टाइप-सुरक्षित प्रतिक्रियाओं के साथ योजना संबंधी अनुरोध निष्पादित करना

## मुख्य अवधारणाएँ

### टाइप-सुरक्षित मॉडल के साथ संरचित योजना

एजेंट C# # क्लासों का उपयोग योजना आउटपुट की संरचना निर्धारित करने के लिए करता है:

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

### संरचित आउटपुट के लिए JSON Schema

एजेंट को TravelPlan स्कीमा से मेल खाने वाली प्रतिक्रियाएँ देने के लिए कॉन्फ़िगर किया गया है:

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

योजना-निर्माता को अपने रूटिंग निर्देश यहाँ से मिलते हैं `ChatOptions.Instructions` और नीचे सूचीबद्ध एजेंटों को उपकार्य सौंपने के लिए उनका उपयोग करता है।

- FlightBooking: फ़्लाइट बुक करने और फ़्लाइट संबंधी जानकारी देने के लिए
- HotelBooking: होटल बुक करने और होटल संबंधी जानकारी देने के लिए
- CarRental: कार बुक करने और कार किराये संबंधी जानकारी देने के लिए
- ActivitiesBooking: गतिविधियाँ बुक करने और गतिविधियों संबंधी जानकारी देने के लिए
- DestinationInfo: गंतव्यों के बारे में जानकारी देने के लिए
- DefaultAgent: सामान्य अनुरोधों को संभालने के लिए

## अपेक्षित आउटपुट

जब आप यात्रा-योजना संबंधी अनुरोध के साथ एजेंट चलाएँगे, तो वह अनुरोध का विश्लेषण करेगा और विशिष्ट एजेंटों को उपयुक्त कार्य सौंपते हुए एक संरचित योजना तैयार करेगा। यह योजना TravelPlan स्कीमा के अनुरूप JSON प्रारूप में होगी।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->