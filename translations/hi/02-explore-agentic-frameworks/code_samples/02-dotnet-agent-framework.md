# 🔍 Microsoft Agent Framework की खोज - बेसिक एजेंट (.NET)

## 📋 सीखने के उद्देश्य

यह उदाहरण .NET में एक बेसिक एजेंट के कार्यान्वयन के माध्यम से Microsoft Agent Framework की मूलभूत अवधारणाओं की पड़ताल करता है। आप एजेंटिक पैटर्न की बुनियादी बातें सीखेंगे और समझेंगे कि C# और .NET इकोसिस्टम का उपयोग करके बुद्धिमान एजेंट अंदरूनी तौर पर कैसे काम करते हैं।

### आप क्या जानेंगे

- 🏗️ **एजेंट आर्किटेक्चर**: .NET में AI एजेंट की बुनियादी संरचना को समझना
- 🛠️ **टूल इंटीग्रेशन**: क्षमताओं को बढ़ाने के लिए एजेंट बाहरी फ़ंक्शन का उपयोग कैसे करते हैं  
- 💬 **बातचीत का प्रवाह**: सत्र प्रबंधन के साथ कई चरणों वाली बातचीत और संदर्भ को प्रबंधित करना
- 🔧 **कॉन्फ़िगरेशन पैटर्न**: .NET में एजेंट सेटअप और प्रबंधन के लिए सर्वोत्तम तरीके

## 🎯 इसमें शामिल प्रमुख अवधारणाएँ

### एजेंटिक फ़्रेमवर्क के सिद्धांत

- **स्वायत्तता**: .NET AI एब्स्ट्रैक्शन का उपयोग करके एजेंट स्वतंत्र निर्णय कैसे लेते हैं
- **प्रतिक्रियाशीलता**: परिवेश में बदलावों और उपयोगकर्ता इनपुट पर प्रतिक्रिया देना
- **सक्रियता**: लक्ष्यों और संदर्भ के आधार पर पहल करना
- **सामाजिक क्षमता**: एजेंट सत्रों के साथ प्राकृतिक भाषा में संवाद करना

### तकनीकी घटक

- **AIAgent**: एजेंट का मुख्य ऑर्केस्ट्रेशन और बातचीत प्रबंधन (.NET)
- **टूल फ़ंक्शन**: C# मेथड और एट्रिब्यूट के साथ एजेंट की क्षमताओं का विस्तार
- **Microsoft Foundry इंटीग्रेशन**: Microsoft Foundry Responses API के माध्यम से भाषा मॉडल का उपयोग
- **सुरक्षित कॉन्फ़िगरेशन**: परिवेश-आधारित एंडपॉइंट प्रबंधन

## 🔧 तकनीकी स्टैक

### मुख्य तकनीकें

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) इंटीग्रेशन
- Azure.AI.Projects क्लाइंट पैटर्न
- प्रोसेस एनवायरनमेंट से परिवेश-आधारित कॉन्फ़िगरेशन

### एजेंट की क्षमताएँ

- प्राकृतिक भाषा को समझना और उत्पन्न करना
- C# एट्रिब्यूट के साथ फ़ंक्शन कॉलिंग और टूल का उपयोग
- बातचीत सत्रों के साथ संदर्भ-जागरूक प्रतिक्रियाएँ
- डिपेंडेंसी इंजेक्शन पैटर्न के साथ विस्तार योग्य आर्किटेक्चर

## 📚 फ़्रेमवर्क की तुलना

यह उदाहरण अन्य एजेंटिक फ़्रेमवर्क की तुलना में Microsoft Agent Framework के दृष्टिकोण को दर्शाता है:

| सुविधा | Microsoft Agent Framework | अन्य फ़्रेमवर्क |
|---------|-------------------------|------------------|
| **इंटीग्रेशन** | नेटिव Microsoft इकोसिस्टम | अलग-अलग स्तर की संगतता |
| **सरलता** | साफ़-सुथरा, सहज API | सेटअप अक्सर जटिल |
| **विस्तारशीलता** | आसान टूल इंटीग्रेशन | फ़्रेमवर्क पर निर्भर |
| **एंटरप्राइज़ के लिए तैयार** | प्रोडक्शन के लिए बनाया गया | फ़्रेमवर्क के अनुसार अलग-अलग |

## 🚀 शुरुआत करना

इस नमूने में एजेंट प्रोसेस के भीतर चलते हैं। वे मॉडल इन्फ़रेंस के लिए प्रोजेक्ट Responses API को कॉल करते हैं; वे Foundry में पंजीकृत एजेंट संस्करण नहीं हैं। पिन किए गए SDK पैकेज में Responses और टूल के कुछ प्रकारों को प्रयोगात्मक चिह्नित किया गया है; उदाहरण उन डायग्नोस्टिक्स को स्पष्ट रूप से ऑप्ट इन करते हैं।

### आवश्यकताएँ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) या उससे उच्चतर
- Microsoft Foundry प्रोजेक्ट और Responses-सक्षम मॉडल डिप्लॉयमेंट वाला [Azure सदस्यता](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` के साथ साइन इन करें

### आवश्यक एनवायरनमेंट वेरिएबल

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

### नमूना कोड

कोड उदाहरण चलाने के लिए,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

या dotnet CLI का उपयोग करके:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

पूरा कोड देखने के लिए [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) देखें।

## 🎓 मुख्य बातें

1. **एजेंट आर्किटेक्चर**: Microsoft Agent Framework .NET में AI एजेंट बनाने के लिए एक साफ़-सुथरा, टाइप-सेफ़ तरीका प्रदान करता है
2. **टूल इंटीग्रेशन**: `[Description]` एट्रिब्यूट से सजाए गए फ़ंक्शन एजेंट के लिए उपलब्ध टूल बन जाते हैं
3. **बातचीत का संदर्भ**: सत्र प्रबंधन पूर्ण संदर्भ-जागरूकता के साथ कई चरणों वाली बातचीत को संभव बनाता है
4. **कॉन्फ़िगरेशन प्रबंधन**: एनवायरनमेंट वेरिएबल और सुरक्षित क्रेडेंशियल प्रबंधन .NET के सर्वोत्तम तरीकों का पालन करते हैं
5. **Microsoft Foundry Responses API**: एजेंट Azure.AI.Projects SDK के माध्यम से Microsoft Foundry Responses API का उपयोग करता है

## 🔗 अतिरिक्त संसाधन

- [Microsoft Agent Framework दस्तावेज़](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET सिंगल फ़ाइल ऐप्स](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->