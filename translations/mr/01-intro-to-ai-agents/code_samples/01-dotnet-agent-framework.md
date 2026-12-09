# 🌍 Microsoft Agent Framework वापरून AI प्रवास नियोजक (.NET)

## 📋 परिस्थितीचा आढावा

या उदाहरणात .NET साठी Microsoft Agent Framework वापरून बुद्धिमान प्रवास नियोजन एजंट कसा तयार करायचा हे दाखवले आहे. हा एजंट जगभरातील यादृच्छिक ठिकाणांसाठी वैयक्तिकृत एक-दिवसीय सहलींचे तपशीलवार नियोजन आपोआप तयार करू शकतो.

### मुख्य क्षमता:

- 🎲 **यादृच्छिक ठिकाणांची निवड**: सुट्टीसाठी ठिकाणे निवडण्याकरिता सानुकूल टूल वापरते
- 🗺️ **बुद्धिमान सहल नियोजन**: दिवसानुसार तपशीलवार प्रवास कार्यक्रम तयार करते
- 🔄 **रिअल-टाइम स्ट्रीमिंग**: तात्काळ आणि स्ट्रीमिंग प्रतिसाद या दोन्हींना समर्थन देते
- 🛠️ **सानुकूल टूल एकत्रीकरण**: एजंटच्या क्षमता कशा वाढवायच्या हे दाखवते

## 🔧 तांत्रिक रचना

### मुख्य तंत्रज्ञान

- **Microsoft Agent Framework**: .NET मध्ये AI एजंट विकसित करण्यासाठीची नवीनतम अंमलबजावणी
- **Microsoft Foundry (Responses API)**: मॉडेल इन्फरन्ससाठी Microsoft Foundry Responses API वापरते
- **Azure Identity**: याद्वारे सुरक्षित साइन-इन `AzureCliCredential` (`az login`)
- **सुरक्षित कॉन्फिगरेशन**: पर्यावरणावर आधारित एंडपॉइंट व्यवस्थापन

### मुख्य घटक

1. **AIAgent**: संभाषणाचा प्रवाह हाताळणारा मुख्य एजंट ऑर्केस्ट्रेटर
2. **सानुकूल टूल्स**: `GetRandomDestination()` एजंटसाठी उपलब्ध असलेले function
3. **Responses क्लायंट**: Microsoft Foundry Responses-आधारित संभाषण इंटरफेस
4. **स्ट्रीमिंग समर्थन**: रिअल-टाइम प्रतिसाद तयार करण्याची क्षमता

### एकत्रीकरण पद्धती

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 सुरुवात करा

या नमुन्यातील एजंट्स प्रक्रियेच्या आत चालतात. मॉडेल इन्फरन्ससाठी ते प्रोजेक्ट Responses API ला कॉल करतात; ते Foundry मधील नोंदणीकृत एजंट आवृत्त्या नाहीत. पिन केलेल्या SDK पॅकेजमधील काही Responses आणि tool प्रकार प्रायोगिक असल्याचे दर्शवले आहे; उदाहरणांमध्ये त्या निदान संदेशांना स्पष्टपणे opt in केले आहे.

### पूर्वतयारी

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) किंवा त्यानंतरची आवृत्ती
- एक [Azure सदस्यता](https://azure.microsoft.com/free/) ज्यामध्ये Microsoft Foundry प्रोजेक्ट आणि Responses-सक्षम मॉडेल डिप्लॉयमेंट आहे
- ही [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — याचा वापर करून साइन इन करा `az login`

### आवश्यक पर्यावरणीय व्हेरिएबल्स

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### नमुना कोड

कोडचे उदाहरण चालवण्यासाठी,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

किंवा dotnet CLI वापरून:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

संपूर्ण कोडसाठी [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) पहा.

## 🎓 मुख्य मुद्दे

1. **एजंटची रचना**: Microsoft Agent Framework .NET मध्ये AI एजंट तयार करण्यासाठी स्वच्छ आणि प्रकार-सुरक्षित पद्धत उपलब्ध करून देते
2. **टूल एकत्रीकरण**: यांनी सजवलेली फंक्शन्स `[Description]` अ‍ॅट्रिब्यूट्स एजंटसाठी उपलब्ध टूल्स बनतात
3. **कॉन्फिगरेशन व्यवस्थापन**: पर्यावरणीय व्हेरिएबल्स आणि सुरक्षित क्रेडेन्शियल हाताळणी .NET च्या सर्वोत्तम पद्धतींनुसार केली जाते
4. **Microsoft Foundry Responses API**: एजंट Azure.AI.Projects SDK द्वारे Microsoft Foundry Responses API वापरतो

## 🔗 अतिरिक्त संसाधने

- [Microsoft Agent Framework दस्तऐवजीकरण](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->