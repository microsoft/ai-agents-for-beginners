# 🎯 Microsoft Foundry (Responses API) (.NET) सह नियोजन आणि डिझाइन पॅटर्न

## 📋 शिकण्याची उद्दिष्टे

हे नोटबुक .NET मधील Microsoft Agent Framework वापरून Microsoft Foundry (Responses API) सह बुद्धिमान एजंट तयार करण्यासाठी एंटरप्राइझ-स्तरीय नियोजन आणि डिझाइन पॅटर्न दर्शवते. जटिल समस्यांचे विघटन करू शकणारे, अनेक टप्प्यांचे उपाय आखू शकणारे आणि .NET च्या एंटरप्राइझ वैशिष्ट्यांसह अत्याधुनिक वर्कफ्लो कार्यान्वित करू शकणारे एजंट तयार करायला तुम्ही शिकाल.

## ⚙️ पूर्वतयारी आणि सेटअप

या नमुन्यातील एजंट प्रक्रिया-अंतर्गत चालतात. मॉडेल इन्फरन्ससाठी ते प्रोजेक्ट Responses API ला कॉल करतात; ते Foundry मधील नोंदणीकृत एजंट आवृत्त्या नाहीत. पिन केलेल्या SDK पॅकेजेसमध्ये Responses आणि tool प्रकारांपैकी काही प्रायोगिक असल्याचे नमूद केले आहे; उदाहरणे त्या निदानांसाठी स्पष्टपणे opt in करतात.

**विकास पर्यावरण:**
- .NET 10 SDK किंवा उच्च आवृत्ती
- .NET 10 सपोर्टसह Visual Studio किंवा C# एक्स्टेंशनसह VS Code
- Microsoft Foundry प्रोजेक्ट आणि Responses-सक्षम मॉडेल डिप्लॉयमेंट असलेले Azure सदस्यत्व
- Azure CLI — `az login` वापरून साइन इन करा

**आवश्यक अवलंबित्वे:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**पर्यावरण कॉन्फिगरेशन (.env फाइल):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## कोड चालवणे

या धड्यात .NET Single File App अंमलबजावणी समाविष्ट आहे. ती चालवण्यासाठी:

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

## कोड अंमलबजावणी

संपूर्ण अंमलबजावणी `07-dotnet-agent-framework.cs` येथे उपलब्ध आहे, ज्यामध्ये हे दाखवले आहे:

- DotNetEnv वापरून पर्यावरण कॉन्फिगरेशन लोड करणे
- Microsoft Foundry क्लायंट कॉन्फिगर करणे आणि `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` वापरून AI एजंट तयार करणे
- JSON serialization सह संरचित डेटा मॉडेल्स (Plan आणि TravelPlan) परिभाषित करणे
- JSON schema वापरून संरचित आउटपुटसह AI एजंट तयार करणे
- प्रकार-सुरक्षित प्रतिसादांसह नियोजन विनंत्या कार्यान्वित करणे

## मुख्य संकल्पना

### प्रकार-सुरक्षित मॉडेल्ससह संरचित नियोजन

नियोजन आउटपुटची रचना परिभाषित करण्यासाठी एजंट C# क्लासेस वापरतो:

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

### संरचित आउटपुटसाठी JSON Schema

TravelPlan schema शी जुळणारे प्रतिसाद देण्यासाठी एजंट कॉन्फिगर केलेला आहे:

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

### नियोजन एजंटच्या सूचना

प्लॅनरला त्याच्या रूटिंग सूचना `ChatOptions.Instructions` द्वारे मिळतात आणि त्या वापरून तो खाली सूचीबद्ध एजंटना उपकार्ये नेमून देतो.

- FlightBooking: फ्लाइट बुक करण्यासाठी आणि फ्लाइटची माहिती देण्यासाठी
- HotelBooking: हॉटेल बुक करण्यासाठी आणि हॉटेलची माहिती देण्यासाठी
- CarRental: कार बुक करण्यासाठी आणि कार भाड्याने घेण्याची माहिती देण्यासाठी
- ActivitiesBooking: उपक्रम बुक करण्यासाठी आणि उपक्रमांची माहिती देण्यासाठी
- DestinationInfo: गंतव्यस्थानांची माहिती देण्यासाठी
- DefaultAgent: सामान्य विनंत्या हाताळण्यासाठी

## अपेक्षित आउटपुट

प्रवास नियोजनाच्या विनंतीसह एजंट चालवल्यावर, तो विनंतीचे विश्लेषण करेल आणि विशेष एजंटना योग्य कार्ये नेमून देणारी संरचित योजना तयार करेल; ही योजना TravelPlan schema शी सुसंगत JSON स्वरूपात असेल.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->