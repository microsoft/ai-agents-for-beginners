# 🔍 Microsoft Agent Framework चा परिचय — मूलभूत एजंट (.NET)

## 📋 शिकण्याची उद्दिष्टे

या उदाहरणात .NET मधील मूलभूत एजंटच्या अंमलबजावणीद्वारे Microsoft Agent Framework च्या मूलभूत संकल्पनांचा अभ्यास केला आहे. तुम्ही एजंटिक पॅटर्न शिकाल आणि C वापरून बुद्धिमान एजंट्स अंतर्गत कसे कार्य करतात हे समजून घ्याल# आणि .NET परिसंस्था.

### तुम्हाला काय जाणून घेता येईल

- 🏗️ **एजंट आर्किटेक्चर**: .NET मधील AI एजंट्सची मूलभूत रचना समजून घेणे
- 🛠️ **टूल एकत्रीकरण**: क्षमता वाढवण्यासाठी एजंट बाह्य फंक्शन्सचा वापर कसे करतात  
- 💬 **संभाषणाचा प्रवाह**: सत्र व्यवस्थापनाद्वारे अनेक फेऱ्यांची संभाषणे आणि संदर्भ व्यवस्थापित करणे
- 🔧 **कॉन्फिगरेशन पॅटर्न**: .NET मध्ये एजंट सेटअप आणि व्यवस्थापनासाठी सर्वोत्तम पद्धती

## 🎯 समाविष्ट केलेल्या मुख्य संकल्पना

### एजंटिक फ्रेमवर्कची तत्त्वे

- **स्वायत्तता**: .NET AI अ‍ॅब्स्ट्रॅक्शन्स वापरून एजंट स्वतंत्रपणे निर्णय कसे घेतात
- **प्रतिक्रियाशीलता**: पर्यावरणातील बदलांना आणि वापरकर्त्याच्या इनपुटला प्रतिसाद देणे
- **पुढाकार घेण्याची क्षमता**: उद्दिष्टे आणि संदर्भ यांच्या आधारे पुढाकार घेणे
- **सामाजिक क्षमता**: एजंट सत्रांद्वारे नैसर्गिक भाषेत संवाद साधणे

### तांत्रिक घटक

- **AIAgent**: मुख्य एजंट ऑर्केस्ट्रेशन आणि संभाषण व्यवस्थापन (.NET)
- **टूल फंक्शन्स**: C वापरून एजंटच्या क्षमता वाढवणे# पद्धती आणि अ‍ॅट्रिब्यूट्स
- **Microsoft Foundry एकत्रीकरण**: Microsoft Foundry Responses API द्वारे भाषा मॉडेल्सचा लाभ घेणे
- **सुरक्षित कॉन्फिगरेशन**: पर्यावरणावर आधारित एंडपॉइंट व्यवस्थापन

## 🔧 तांत्रिक स्टॅक

### मुख्य तंत्रज्ञान

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) एकत्रीकरण
- Azure.AI.Projects क्लायंट पॅटर्न
- प्रक्रिया वातावरणातून पर्यावरणावर आधारित कॉन्फिगरेशन

### एजंटच्या क्षमता

- नैसर्गिक भाषा समजून घेणे आणि निर्मिती
- C वापरून फंक्शन कॉलिंग आणि टूलचा वापर# अ‍ॅट्रिब्यूट्स
- संभाषण सत्रांसह संदर्भ-जाणिवेने दिलेली उत्तरे
- डिपेंडन्सी इंजेक्शन पॅटर्नसह विस्तारक्षम आर्किटेक्चर

## 📚 फ्रेमवर्कची तुलना

हे उदाहरण Microsoft Agent Framework ची पद्धत इतर एजंटिक फ्रेमवर्कशी तुलना करून दाखवते:

| वैशिष्ट्य | Microsoft Agent Framework | इतर फ्रेमवर्क |
|---------|-------------------------|------------------|
| **एकत्रीकरण** | Microsoft परिसंस्थेशी अंगभूत एकत्रीकरण | विविध प्रकारची सुसंगतता |
| **साधेपणा** | स्वच्छ, सहज समजणारा API | अनेकदा गुंतागुंतीचा सेटअप |
| **विस्तारक्षमता** | टूल्सचे सहज एकत्रीकरण | फ्रेमवर्कवर अवलंबून |
| **एंटरप्राइझसाठी सज्ज** | उत्पादन वातावरणासाठी बनवलेले | फ्रेमवर्कनुसार बदलते |

## 🚀 सुरुवात करा

या नमुन्यातील एजंट्स प्रक्रिया-अंतर्गत चालतात. मॉडेल इन्फरन्ससाठी ते प्रोजेक्ट Responses API ला कॉल करतात; ते Foundry मध्ये नोंदणीकृत एजंट आवृत्त्या नाहीत. पिन केलेल्या SDK पॅकेजेसमध्ये काही Responses आणि टूल प्रकार प्रायोगिक म्हणून चिन्हांकित आहेत; उदाहरणांमध्ये त्या डायग्नॉस्टिक्सना स्पष्टपणे संमती दिली आहे.

### पूर्वतयारी

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) किंवा त्याहून पुढील आवृत्ती
- एक [Azure सदस्यता](https://azure.microsoft.com/free/) ज्यामध्ये Microsoft Foundry प्रोजेक्ट आणि Responses-सक्षम मॉडेल डिप्लॉयमेंट आहे
- हे [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — यासह साइन इन करा `az login`

### आवश्यक पर्यावरणीय चल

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

किंवा dotnet CLI वापरून:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

संपूर्ण कोडसाठी [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) पहा.

## 🎓 मुख्य निष्कर्ष

1. **एजंट आर्किटेक्चर**: Microsoft Agent Framework .NET मध्ये AI एजंट तयार करण्यासाठी स्वच्छ, प्रकार-सुरक्षित पद्धत उपलब्ध करून देते
2. **टूल एकत्रीकरण**: यांनी सजवलेली फंक्शन्स `[Description]` अ‍ॅट्रिब्यूट्स एजंटसाठी उपलब्ध टूल्स बनतात
3. **संभाषणाचा संदर्भ**: सत्र व्यवस्थापनामुळे संपूर्ण संदर्भ-जाणिवेसह अनेक फेऱ्यांची संभाषणे शक्य होतात
4. **कॉन्फिगरेशन व्यवस्थापन**: पर्यावरणीय चल आणि सुरक्षित क्रेडेन्शियल हाताळणी .NET च्या सर्वोत्तम पद्धतींनुसार केली जाते
5. **Microsoft Foundry Responses API**: एजंट Azure.AI.Projects SDK द्वारे Microsoft Foundry Responses API वापरतो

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