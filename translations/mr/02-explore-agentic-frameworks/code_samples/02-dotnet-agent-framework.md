# 🔍 Microsoft Agent Framework चा शोध - Basic Agent (.NET)

## 📋 शिकण्याची उद्दिष्टे

हे उदाहरण .NET मधील मूलभूत एजंट अंमलबजावणीद्वारे Microsoft Agent Framework च्या मूलभूत संकल्पनांचा शोध घेते. तुम्ही एजंटचे मुख्य नमुने शिकाल आणि C# व .NET परिसंस्थेचा वापर करून हुशार एजंट अंतर्गत कसे कार्य करतात हे समजून घ्याल.

### तुम्हाला काय जाणून घेता येईल

- 🏗️ **एजंट आर्किटेक्चर**: .NET मधील AI एजंटची मूलभूत रचना समजून घेणे
- 🛠️ **टूल इंटिग्रेशन**: क्षमता वाढवण्यासाठी एजंट बाह्य फंक्शन्सचा वापर कसे करतात  
- 💬 **संभाषणाचा प्रवाह**: सत्र व्यवस्थापनाद्वारे अनेक टप्प्यांतील संभाषणे आणि संदर्भ व्यवस्थापित करणे
- 🔧 **कॉन्फिगरेशनचे नमुने**: .NET मध्ये एजंट सेटअप आणि व्यवस्थापनासाठी सर्वोत्तम पद्धती

## 🎯 समाविष्ट केलेल्या महत्त्वाच्या संकल्पना

### एजंटिक फ्रेमवर्कची तत्त्वे

- **स्वायत्तता**: .NET AI अमूर्तीकरणांचा वापर करून एजंट स्वतंत्र निर्णय कसे घेतात
- **प्रतिक्रियाशीलता**: पर्यावरणातील बदल आणि वापरकर्त्याच्या इनपुटला प्रतिसाद देणे
- **पुढाकार**: उद्दिष्टे आणि संदर्भाच्या आधारे पुढाकार घेणे
- **सामाजिक क्षमता**: एजंट सत्रांद्वारे नैसर्गिक भाषेत संवाद साधणे

### तांत्रिक घटक

- **AIAgent**: एजंटचे मुख्य ऑर्केस्ट्रेशन आणि संभाषण व्यवस्थापन (.NET)
- **टूल फंक्शन्स**: C# मेथड्स आणि अ‍ॅट्रिब्यूट्सद्वारे एजंटच्या क्षमता वाढवणे
- **Microsoft Foundry इंटिग्रेशन**: Microsoft Foundry Responses API द्वारे भाषा मॉडेल्सचा लाभ घेणे
- **सुरक्षित कॉन्फिगरेशन**: पर्यावरणावर आधारित एंडपॉइंट व्यवस्थापन

## 🔧 तांत्रिक स्टॅक

### मुख्य तंत्रज्ञान

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) इंटिग्रेशन
- Azure.AI.Projects क्लायंटचे नमुने
- प्रक्रिया वातावरणातून पर्यावरणावर आधारित कॉन्फिगरेशन

### एजंटची क्षमता

- नैसर्गिक भाषा समजून घेणे आणि निर्माण करणे
- C# अ‍ॅट्रिब्यूट्सद्वारे फंक्शन कॉलिंग आणि टूलचा वापर
- संभाषण सत्रांसह संदर्भ-जाणिवेने दिलेली उत्तरे
- डिपेंडन्सी इंजेक्शनच्या नमुन्यांसह विस्तारक्षम आर्किटेक्चर

## 📚 फ्रेमवर्कची तुलना

हे उदाहरण इतर एजंटिक फ्रेमवर्कच्या तुलनेत Microsoft Agent Framework चा दृष्टिकोन दर्शवते:

| वैशिष्ट्य | Microsoft Agent Framework | इतर फ्रेमवर्क |
|---------|-------------------------|------------------|
| **इंटिग्रेशन** | मूळ Microsoft परिसंस्था | विविध सुसंगतता |
| **साधेपणा** | स्वच्छ, सहज समजणारा API | अनेकदा गुंतागुंतीचा सेटअप |
| **विस्तारक्षमता** | सुलभ टूल इंटिग्रेशन | फ्रेमवर्कवर अवलंबून |
| **एंटरप्राइझसाठी सज्ज** | उत्पादनासाठी तयार केलेले | फ्रेमवर्कनुसार बदलते |

## 🚀 सुरुवात करा

या नमुन्यातील एजंट प्रक्रिया चालू असताना कार्य करतात. मॉडेल इन्फरन्ससाठी ते प्रोजेक्ट Responses API कॉल करतात; ते Foundry मधील नोंदणीकृत एजंट आवृत्त्या नाहीत. पिन केलेल्या SDK पॅकेजेसमधील काही Responses आणि tool प्रकार प्रायोगिक असल्याचे दर्शवले आहे; उदाहरणे स्पष्टपणे त्या डायग्नोस्टिक्सना संमती देतात.

### पूर्वतयारी

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) किंवा त्यानंतरची आवृत्ती
- Microsoft Foundry प्रोजेक्ट आणि Responses-सक्षम मॉडेल डिप्लॉयमेंट असलेली [Azure सदस्यता](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` वापरून साइन इन करा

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

किंवा dotnet CLI वापरून:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

संपूर्ण कोडसाठी [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) पहा.

## 🎓 महत्त्वाचे निष्कर्ष

1. **एजंट आर्किटेक्चर**: Microsoft Agent Framework .NET मध्ये AI एजंट तयार करण्यासाठी स्वच्छ, प्रकार-सुरक्षित दृष्टिकोन प्रदान करते
2. **टूल इंटिग्रेशन**: `[Description]` अ‍ॅट्रिब्यूट्सने सजवलेली फंक्शन्स एजंटसाठी उपलब्ध टूल्स बनतात
3. **संभाषणाचा संदर्भ**: सत्र व्यवस्थापनामुळे पूर्ण संदर्भ-जाणिवेसह अनेक टप्प्यांतील संभाषणे शक्य होतात
4. **कॉन्फिगरेशन व्यवस्थापन**: पर्यावरणीय व्हेरिएबल्स आणि सुरक्षित क्रेडेन्शियल हाताळणी .NET च्या सर्वोत्तम पद्धतींनुसार असतात
5. **Microsoft Foundry Responses API**: एजंट Azure.AI.Projects SDK द्वारे Microsoft Foundry Responses API वापरतो

## 🔗 अतिरिक्त संसाधने

- [Microsoft Agent Framework दस्तऐवजीकरण](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET सिंगल फाइल अ‍ॅप्स](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->