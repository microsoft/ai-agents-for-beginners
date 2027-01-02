# 🌍 Microsoft Agent Framework के साथ AI ट्रैवल एजेंट (.NET)

## 📋 परिदृश्य का अवलोकन

यह उदाहरण दर्शाता है कि .NET के लिए Microsoft Agent Framework का उपयोग करके एक बुद्धिमान यात्रा-योजना एजेंट कैसे बनाया जाए। यह एजेंट दुनिया भर के यादृच्छिक गंतव्यों के लिए व्यक्तिगत दिन-यात्रा कार्यक्रम अपने-आप तैयार कर सकता है।

### मुख्य क्षमताएँ:

- 🎲 **यादृच्छिक गंतव्य चुनना**: छुट्टियों के स्थान चुनने के लिए कस्टम टूल का उपयोग करता है
- 🗺️ **बुद्धिमान यात्रा-योजना**: हर दिन के लिए विस्तृत यात्रा-कार्यक्रम बनाता है
- 🔄 **रीयल-टाइम स्ट्रीमिंग**: तत्काल और स्ट्रीमिंग—दोनों तरह के प्रतिसादों का समर्थन करता है
- 🛠️ **कस्टम टूल एकीकरण**: एजेंट की क्षमताओं को बढ़ाने का तरीका प्रदर्शित करता है

## 🔧 तकनीकी संरचना

### मुख्य तकनीकें

- **Microsoft Agent Framework**: .NET में AI एजेंट विकसित करने का नवीनतम कार्यान्वयन
- **Microsoft Foundry (Responses API)**: मॉडल इन्फ़रेंस के लिए Microsoft Foundry Responses API का उपयोग करता है
- **Azure Identity**: इसके माध्यम से सुरक्षित साइन-इन `AzureCliCredential` (`az login`)
- **सुरक्षित कॉन्फ़िगरेशन**: पर्यावरण-आधारित एंडपॉइंट प्रबंधन

### मुख्य घटक

1. **AIAgent**: मुख्य एजेंट ऑर्केस्ट्रेटर, जो बातचीत के प्रवाह को संभालता है
2. **कस्टम टूल**: `GetRandomDestination()` एजेंट के लिए उपलब्ध function
3. **Responses Client**: Microsoft Foundry Responses पर आधारित बातचीत इंटरफ़ेस
4. **स्ट्रीमिंग समर्थन**: रीयल-टाइम प्रतिसाद तैयार करने की क्षमताएँ

### एकीकरण पैटर्न

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 शुरुआत करें

इस नमूने के एजेंट प्रक्रिया के भीतर चलते हैं। वे मॉडल इन्फ़रेंस के लिए प्रोजेक्ट Responses API को कॉल करते हैं; वे Foundry में पंजीकृत एजेंट संस्करण नहीं हैं। पिन किए गए SDK पैकेज, Responses और टूल के कुछ प्रकारों को प्रायोगिक के रूप में चिह्नित करते हैं; उदाहरण इन डायग्नोस्टिक्स के लिए स्पष्ट रूप से ऑप्ट इन करते हैं।

### आवश्यकताएँ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) या इससे नया संस्करण
- एक [Azure सदस्यता](https://azure.microsoft.com/free/) जिसमें Microsoft Foundry प्रोजेक्ट और Responses-सक्षम मॉडल डिप्लॉयमेंट हो
- इसके लिए [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — इससे साइन इन करें `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

या dotnet CLI का उपयोग करके:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

पूरा कोड देखने के लिए [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) देखें।

## 🎓 मुख्य सीख

1. **एजेंट आर्किटेक्चर**: Microsoft Agent Framework, .NET में AI एजेंट बनाने के लिए एक साफ़-सुथरा, टाइप-सुरक्षित तरीका प्रदान करता है
2. **टूल एकीकरण**: इनसे सजाए गए फ़ंक्शन `[Description]` एट्रिब्यूट एजेंट के लिए उपलब्ध टूल बन जाते हैं
3. **कॉन्फ़िगरेशन प्रबंधन**: पर्यावरण चर और सुरक्षित क्रेडेंशियल प्रबंधन .NET की सर्वोत्तम प्रथाओं का पालन करते हैं
4. **Microsoft Foundry Responses API**: एजेंट Azure.AI.Projects SDK के माध्यम से Microsoft Foundry Responses API का उपयोग करता है

## 🔗 अतिरिक्त संसाधन

- [Microsoft Agent Framework दस्तावेज़ीकरण](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->