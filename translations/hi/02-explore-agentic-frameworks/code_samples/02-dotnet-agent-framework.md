# 🔍 Microsoft Agent Framework की खोज — मूल Agent (.NET)

## 📋 सीखने के उद्देश्य

यह उदाहरण .NET में एक मूल Agent कार्यान्वयन के माध्यम से Microsoft Agent Framework की मौलिक अवधारणाओं को समझाता है। आप मुख्य एजेंटिक पैटर्न सीखेंगे और समझेंगे कि C का उपयोग करके बुद्धिमान Agent पर्दे के पीछे कैसे काम करते हैं# और .NET पारिस्थितिकी तंत्र।

### आप क्या जानेंगे

- 🏗️ **Agent आर्किटेक्चर**: .NET में AI Agent की मूल संरचना को समझना
- 🛠️ **टूल एकीकरण**: Agent क्षमताओं को बढ़ाने के लिए बाहरी फ़ंक्शन का उपयोग कैसे करते हैं  
- 💬 **बातचीत का प्रवाह**: सेशन प्रबंधन के साथ कई चरणों वाली बातचीत और संदर्भ का प्रबंधन
- 🔧 **कॉन्फ़िगरेशन पैटर्न**: .NET में Agent सेटअप और प्रबंधन के सर्वोत्तम तरीके

## 🎯 शामिल प्रमुख अवधारणाएँ

### एजेंटिक Framework के सिद्धांत

- **स्वायत्तता**: .NET AI एब्स्ट्रैक्शन का उपयोग करके Agent स्वतंत्र निर्णय कैसे लेते हैं
- **प्रतिक्रियाशीलता**: पर्यावरण में होने वाले बदलावों और उपयोगकर्ता के इनपुट पर प्रतिक्रिया देना
- **सक्रियता**: लक्ष्यों और संदर्भ के आधार पर पहल करना
- **सामाजिक क्षमता**: Agent सेशन के साथ प्राकृतिक भाषा में बातचीत करना

### तकनीकी घटक

- **AIAgent**: मुख्य Agent ऑर्केस्ट्रेशन और बातचीत प्रबंधन (.NET)
- **टूल फ़ंक्शन**: C के साथ Agent क्षमताओं को बढ़ाना# मेथड और एट्रिब्यूट
- **Microsoft Foundry एकीकरण**: Microsoft Foundry Responses API के माध्यम से भाषा मॉडल का उपयोग करना
- **सुरक्षित कॉन्फ़िगरेशन**: पर्यावरण-आधारित एंडपॉइंट प्रबंधन

## 🔧 तकनीकी स्टैक

### मुख्य तकनीकें

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) एकीकरण
- Azure.AI.Projects क्लाइंट पैटर्न
- प्रोसेस के पर्यावरण से पर्यावरण-आधारित कॉन्फ़िगरेशन

### Agent की क्षमताएँ

- प्राकृतिक भाषा को समझना और उत्पन्न करना
- C के साथ फ़ंक्शन कॉलिंग और टूल का उपयोग# एट्रिब्यूट
- बातचीत सेशन के साथ संदर्भ-जागरूक प्रतिक्रियाएँ
- डिपेंडेंसी इंजेक्शन पैटर्न के साथ विस्तार योग्य आर्किटेक्चर

## 📚 Framework की तुलना

यह उदाहरण अन्य एजेंटिक Framework की तुलना में Microsoft Agent Framework के दृष्टिकोण को प्रदर्शित करता है:

| विशेषता | Microsoft Agent Framework | अन्य Framework |
|---------|-------------------------|------------------|
| **एकीकरण** | Microsoft इकोसिस्टम के साथ मूल एकीकरण | अलग-अलग स्तर की अनुकूलता |
| **सरलता** | स्वच्छ, सहज API | अक्सर जटिल सेटअप |
| **विस्तार-क्षमता** | आसान टूल एकीकरण | Framework पर निर्भर |
| **एंटरप्राइज़ के लिए तैयार** | प्रोडक्शन के लिए निर्मित | Framework के अनुसार भिन्न |

## 🚀 शुरुआत करें

इस नमूने के Agent प्रोसेस के भीतर चलते हैं। वे मॉडल इन्फ़रेंस के लिए प्रोजेक्ट Responses API को कॉल करते हैं; वे Foundry में पंजीकृत Agent संस्करण नहीं हैं। पिन किए गए SDK पैकेज कुछ Responses और टूल प्रकारों को प्रयोगात्मक के रूप में चिह्नित करते हैं; उदाहरण स्पष्ट रूप से उन डायग्नोस्टिक्स को सक्षम करते हैं।

### आवश्यकताएँ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) या उससे ऊपर
- एक [Azure सदस्यता](https://azure.microsoft.com/free/) जिसमें Microsoft Foundry प्रोजेक्ट और Responses-सक्षम मॉडल डिप्लॉयमेंट हो
- Azure CLI में [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — साइन इन करें `az login`

### आवश्यक पर्यावरण चर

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

पूरा कोड देखने के लिए [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) ।

## 🎓 मुख्य सीख

1. **Agent आर्किटेक्चर**: Microsoft Agent Framework .NET में AI Agent बनाने के लिए एक स्वच्छ, प्रकार-सुरक्षित दृष्टिकोण प्रदान करता है
2. **टूल एकीकरण**: से सजाए गए फ़ंक्शन `[Description]` एट्रिब्यूट Agent के लिए उपलब्ध टूल बन जाते हैं
3. **बातचीत का संदर्भ**: सेशन प्रबंधन पूर्ण संदर्भ-जागरूकता के साथ कई चरणों वाली बातचीत संभव बनाता है
4. **कॉन्फ़िगरेशन प्रबंधन**: पर्यावरण चर और सुरक्षित क्रेडेंशियल प्रबंधन .NET के सर्वोत्तम तरीकों का पालन करते हैं
5. **Microsoft Foundry Responses API**: Agent Azure.AI.Projects SDK के माध्यम से Microsoft Foundry Responses API का उपयोग करता है

## 🔗 अतिरिक्त संसाधन

- [Microsoft Agent Framework दस्तावेज़](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->