# Microsoft Foundry सह नियोजन आणि डिझाइन पॅटर्न (Responses API) (.NET)

## 📋 शिकण्याची उद्दिष्टे

या नोटबुकमध्ये .NET मधील Microsoft Agent Framework आणि Microsoft Foundry वापरून बुद्धिमान एजंट तयार करण्यासाठी एंटरप्राइझ-स्तरीय नियोजन आणि डिझाइन पॅटर्न दाखवले आहेत (Responses API)वापरून जटिल समस्या टप्प्यांमध्ये विभागणारे, अनेक टप्प्यांतील उपायांचे नियोजन करणारे आणि .NET च्या एंटरप्राइझ वैशिष्ट्यांसह गुंतागुंतीचे कार्यप्रवाह राबवणारे एजंट तयार करायला तुम्ही शिकाल.

## ⚙️ पूर्वतयारी आणि सेटअप

या नमुन्यातील एजंट्स प्रक्रियेत चालतात. मॉडेल इन्फरन्ससाठी ते प्रोजेक्टच्या Responses API ला कॉल करतात; ते Foundry मधील नोंदणीकृत एजंट आवृत्त्या नाहीत. पिन केलेल्या SDK पॅकेजमधील काही Responses आणि tool प्रकार प्रायोगिक म्हणून चिन्हांकित आहेत; उदाहरणांमध्ये त्या निदानांसाठी स्पष्टपणे परवानगी दिली आहे.

**विकास पर्यावरण:**
- .NET 10 SDK किंवा त्यानंतरची आवृत्ती
- .NET 10 समर्थनासह Visual Studio किंवा C# एक्स्टेंशनसह VS Code
- Microsoft Foundry प्रोजेक्ट आणि Responses-सक्षम मॉडेल डिप्लॉयमेंट असलेली Azure सदस्यता
- Azure CLI — यासह साइन इन करा `az login`

**आवश्यक अवलंबने:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**पर्यावरण संरचना (.env फाइल):**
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

संपूर्ण अंमलबजावणी येथे उपलब्ध आहे `07-dotnet-agent-framework.cs`, ज्यामध्ये पुढील गोष्टी दाखवल्या आहेत:

- DotNetEnv वापरून पर्यावरण संरचना लोड करणे
- Microsoft Foundry क्लायंट कॉन्फिगर करणे आणि वापरून AI एजंट तयार करणे `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- संरचित डेटा मॉडेल परिभाषित करणे (Plan आणि TravelPlan) JSON सिरीयलायझेशनसह
- JSON schema वापरून संरचित आउटपुट देणारा AI एजंट तयार करणे
- टाइप-सुरक्षित प्रतिसादांसह नियोजन विनंत्या कार्यान्वित करणे

## मुख्य संकल्पना

### टाइप-सुरक्षित मॉडेल्ससह संरचित नियोजन

एजंट C# # वर्गांचा वापर नियोजन आउटपुटची रचना परिभाषित करण्यासाठी करतो:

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

TravelPlan स्कीमाशी जुळणारे प्रतिसाद देण्यासाठी एजंट कॉन्फिगर केला आहे:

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

### नियोजन एजंटसाठी सूचना

नियोजकाला त्याच्या राउटिंग सूचना `ChatOptions.Instructions` मार्फत मिळतात आणि त्यांचा वापर करून तो खाली सूचीबद्ध एजंटना उपकार्ये सोपवतो.

- FlightBooking: विमानांची बुकिंग करण्यासाठी आणि विमानांची माहिती देण्यासाठी
- HotelBooking: हॉटेल्सची बुकिंग करण्यासाठी आणि हॉटेल्सची माहिती देण्यासाठी
- CarRental: गाड्यांची बुकिंग करण्यासाठी आणि कार भाड्याने घेण्याची माहिती देण्यासाठी
- ActivitiesBooking: उपक्रमांची बुकिंग करण्यासाठी आणि उपक्रमांची माहिती देण्यासाठी
- DestinationInfo: गंतव्यस्थानांविषयी माहिती देण्यासाठी
- DefaultAgent: सर्वसाधारण विनंत्या हाताळण्यासाठी

## अपेक्षित आउटपुट

तुम्ही प्रवास नियोजनाची विनंती देऊन एजंट चालवल्यावर, तो विनंतीचे विश्लेषण करेल आणि योग्य कार्ये विशेष एजंटना सोपवणारा संरचित आराखडा तयार करेल. हा आराखडा TravelPlan स्कीमाशी सुसंगत JSON स्वरूपात असेल.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->