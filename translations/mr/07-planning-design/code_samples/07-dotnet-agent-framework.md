# 🎯 Azure OpenAI (Responses API) सह नियोजन आणि डिझाइन पॅटर्न (.NET)

## 📋 शिकण्याची उद्दिष्टे

हा नोटबुक Microsoft Agent Framework वापरून .NET मध्ये Azure OpenAI (Responses API) सह बुद्धिमान एजंट तयार करण्यासाठी एंटरप्राइझ-ग्रेड नियोजन आणि डिझाइन पॅटर्न दाखवतो. तुम्ही असे एजंट तयार करायला शिकलात जे जटिल समस्या विघटित करू शकतात, बहु-टप्प्यांच्या उपायांची योजना करू शकतात, आणि .NET च्या एंटरप्राइझ वैशिष्ट्यांसह प्रगत वर्कफ्लो अंमलात आणू शकतात.

## ⚙️ पूर्वअटी आणि सेटअप

**डेव्हलपमेंट एनवायरमेंट:**
- .NET 9.0 SDK किंवा त्याहून अधिक आवृत्ती
- Visual Studio 2022 किंवा C# एक्सटेंशनसह VS Code
- Azure OpenAI संसाधन आणि मॉडेल डिप्लॉयमेंटसह Azure सदस्यता
- Azure CLI — `az login` ने साइन इन करा

**आवश्यक अवलंबित्वे:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**एनवायरमेंट कॉन्फिगरेशन (.env फाइल):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## कोड चालवणे

या धड्यात .NET सिंगल फाइल अॅप अंमलबजावणी समाविष्ट आहे. ते चालवण्यासाठी:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

किंवा dotnet run कमांड वापरा:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## कोडची अंमलबजावणी

संपूर्ण अंमलबजावणी `07-dotnet-agent-framework.cs` मध्ये उपलब्ध आहे, ज्यामध्ये दाखवले आहे:

- DotNetEnv सह एनवायरमेंट कॉन्फिगरेशन लोड करणे
- Azure OpenAI क्लायंट कॉन्फिगर करणे आणि `GetChatClient().AsAIAgent()` वापरून AI एजंट तयार करणे
- JSON सिरियलायझेशनसह रचनेत डेटा मॉडेल्स (Plan आणि TravelPlan) परिभाषित करणे
- JSON स्कीमाचा वापर करून रचनेत आउटपुटसह AI एजंट तयार करणे
- प्रकार-सुरक्षित प्रतिसादांसह नियोजन विनंत्या अंमलात आणणे

## मुख्य संकल्पना

### प्रकार-सुरक्षित मॉडेल्ससह रचनेत नियोजन

एजंट नियोजन आउटपुटची रचना निश्चित करण्यासाठी C# वर्ग वापरतो:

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

### रचनेत आउटपुटसाठी JSON स्कीमा

एजंटला TravelPlan स्कीमासह जुळणारे प्रतिसाद परत करण्यासाठी कॉन्फिगर केले आहे:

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

### नियोजन एजंट सूचना

नियोजकाला त्याचे रूटिंग निर्देश `ChatOptions.Instructions` मार्फत मिळतात आणि तो खालील एजंट्सना उपकार्ये नियुक्त करतो.

- FlightBooking: फ्लाइट बुकिंगसाठी आणि फ्लाइट माहिती प्रदान करण्यासाठी
- HotelBooking: हॉटेल बुकिंगसाठी आणि हॉटेल माहिती पुरवण्यासाठी
- CarRental: कार भाड्याने देण्यासाठी आणि कार भाड्याबाबत माहिती मिळवण्यासाठी
- ActivitiesBooking: क्रियाकलापांच्या बुकिंगसाठी आणि क्रियाकलाप माहिती प्रदान करण्यासाठी
- DestinationInfo: स्थळांबाबत माहिती पुरवण्यासाठी
- DefaultAgent: सामान्य विनंत्या हाताळण्यासाठी

## अपेक्षित आउटपुट

जेव्हा तुम्ही प्रवास नियोजन विनंतीसह एजंट चालवाल, तेव्हा तो विनंतीचे विश्लेषण करेल आणि तज्ज्ञ एजंट्सना योग्य टास्क नियुक्तीसहित रचनेत आराखडा तयार करेल, जो TravelPlan स्कीमाशी अनुरूप JSON स्वरूपात असेल.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->