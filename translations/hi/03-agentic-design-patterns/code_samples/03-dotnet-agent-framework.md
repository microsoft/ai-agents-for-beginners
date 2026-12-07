# 🎨 Microsoft Foundry (Responses API) के साथ एजेंटिक डिज़ाइन पैटर्न (.NET)

## 📋 सीखने के उद्देश्य

यह उदाहरण Microsoft Foundry (Responses API) एकीकरण के साथ .NET में Microsoft Agent Framework का उपयोग करके बुद्धिमान एजेंट बनाने के लिए एंटरप्राइज़-स्तरीय डिज़ाइन पैटर्न दर्शाता है। आप पेशेवर पैटर्न और आर्किटेक्चरल तरीकों के बारे में सीखेंगे, जो एजेंट को प्रोडक्शन के लिए तैयार, रखरखाव योग्य और स्केलेबल बनाते हैं।

### एंटरप्राइज़ डिज़ाइन पैटर्न

- 🏭 **Factory Pattern**: डिपेंडेंसी इंजेक्शन के साथ मानकीकृत एजेंट निर्माण
- 🔧 **Builder Pattern**: फ़्लुएंट एजेंट कॉन्फ़िगरेशन और सेटअप
- 🧵 **Thread-Safe Patterns**: समवर्ती बातचीत का प्रबंधन
- 📋 **Repository Pattern**: व्यवस्थित टूल और क्षमताओं का प्रबंधन

## 🎯 .NET-विशिष्ट आर्किटेक्चरल लाभ

### एंटरप्राइज़ सुविधाएँ

- **Strong Typing**: कंपाइल-टाइम सत्यापन और IntelliSense सहायता
- **Dependency Injection**: अंतर्निहित DI कंटेनर एकीकरण
- **Configuration Management**: IConfiguration और Options पैटर्न
- **Async/Await**: एसिंक्रोनस प्रोग्रामिंग के लिए प्रथम-श्रेणी समर्थन

### प्रोडक्शन-तैयार पैटर्न

- **Logging Integration**: ILogger और संरचित लॉगिंग का समर्थन
- **Health Checks**: अंतर्निहित निगरानी और निदान
- **Configuration Validation**: डेटा एनोटेशन के साथ स्ट्रॉन्ग टाइपिंग
- **Error Handling**: संरचित अपवाद प्रबंधन

## 🔧 तकनीकी आर्किटेक्चर

### मुख्य .NET घटक

- **Microsoft.Extensions.AI**: एकीकृत AI सेवा एब्स्ट्रैक्शन
- **Microsoft.Agents.AI**: एंटरप्राइज़ एजेंट ऑर्केस्ट्रेशन फ़्रेमवर्क
- **Microsoft Foundry (Responses API)**: उच्च-प्रदर्शन API क्लाइंट पैटर्न
- **Configuration System**: appsettings.json और एनवायरनमेंट एकीकरण

### डिज़ाइन पैटर्न का कार्यान्वयन

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ प्रदर्शित एंटरप्राइज़ पैटर्न

### 1. **रचनात्मक पैटर्न**

- **Agent Factory**: एकसमान कॉन्फ़िगरेशन के साथ केंद्रीकृत एजेंट निर्माण
- **Builder Pattern**: जटिल एजेंट कॉन्फ़िगरेशन के लिए फ़्लुएंट API
- **Singleton Pattern**: साझा संसाधन और कॉन्फ़िगरेशन प्रबंधन
- **Dependency Injection**: कम युग्मन और परीक्षण-योग्यता

### 2. **व्यवहार संबंधी पैटर्न**

- **Strategy Pattern**: परस्पर बदली जा सकने वाली टूल निष्पादन रणनीतियाँ
- **Command Pattern**: पूर्ववत/फिर से करने की सुविधा वाले समाहित एजेंट ऑपरेशन
- **Observer Pattern**: इवेंट-आधारित एजेंट जीवनचक्र प्रबंधन
- **Template Method**: मानकीकृत एजेंट निष्पादन वर्कफ़्लो

### 3. **संरचनात्मक पैटर्न**

- **Adapter Pattern**: Microsoft Foundry (Responses API) एकीकरण परत
- **Decorator Pattern**: एजेंट की क्षमता में वृद्धि
- **Facade Pattern**: सरलीकृत एजेंट इंटरैक्शन इंटरफ़ेस
- **Proxy Pattern**: प्रदर्शन के लिए लेज़ी लोडिंग और कैशिंग

## 📚 .NET डिज़ाइन सिद्धांत

### SOLID सिद्धांत

- **Single Responsibility**: प्रत्येक घटक का एक स्पष्ट उद्देश्य होता है
- **Open/Closed**: संशोधन किए बिना विस्तार योग्य
- **Liskov Substitution**: इंटरफ़ेस-आधारित टूल कार्यान्वयन
- **Interface Segregation**: केंद्रित, सुसंगत इंटरफ़ेस
- **Dependency Inversion**: ठोस कार्यान्वयनों पर नहीं, एब्स्ट्रैक्शन पर निर्भर रहें

### क्लीन आर्किटेक्चर

- **Domain Layer**: मुख्य एजेंट और टूल एब्स्ट्रैक्शन
- **Application Layer**: एजेंट ऑर्केस्ट्रेशन और वर्कफ़्लो
- **Infrastructure Layer**: Microsoft Foundry (Responses API) एकीकरण और बाहरी सेवाएँ
- **Presentation Layer**: उपयोगकर्ता इंटरैक्शन और प्रतिक्रिया फ़ॉर्मैटिंग

## 🔒 एंटरप्राइज़ संबंधी विचार

### सुरक्षा

- **Credential Management**: IConfiguration के साथ API कुंजियों का सुरक्षित प्रबंधन
- **Input Validation**: स्ट्रॉन्ग टाइपिंग और डेटा एनोटेशन सत्यापन
- **Output Sanitization**: सुरक्षित प्रतिक्रिया प्रसंस्करण और फ़िल्टरिंग
- **Audit Logging**: ऑपरेशन की व्यापक ट्रैकिंग

### प्रदर्शन

- **Async Patterns**: नॉन-ब्लॉकिंग I/O ऑपरेशन
- **Connection Pooling**: कुशल HTTP क्लाइंट प्रबंधन
- **Caching**: बेहतर प्रदर्शन के लिए प्रतिक्रिया कैशिंग
- **Resource Management**: उचित डिस्पोज़ल और क्लीनअप पैटर्न

### स्केलेबिलिटी

- **Thread Safety**: समवर्ती एजेंट निष्पादन का समर्थन
- **Resource Pooling**: संसाधनों का कुशल उपयोग
- **Load Management**: दर सीमित करना और बैकप्रेशर प्रबंधन
- **Monitoring**: प्रदर्शन मेट्रिक्स और हेल्थ चेक

## 🚀 प्रोडक्शन परिनियोजन

- **Configuration Management**: एनवायरनमेंट-विशिष्ट सेटिंग्स
- **Logging Strategy**: सहसंबंध ID के साथ संरचित लॉगिंग
- **Error Handling**: उचित रिकवरी के साथ वैश्विक अपवाद प्रबंधन
- **Monitoring**: एप्लिकेशन इनसाइट्स और प्रदर्शन काउंटर
- **Testing**: यूनिट टेस्ट, इंटीग्रेशन टेस्ट और लोड टेस्टिंग पैटर्न

.NET के साथ एंटरप्राइज़-स्तरीय बुद्धिमान एजेंट बनाने के लिए तैयार हैं? आइए कुछ मज़बूत आर्किटेक्चर तैयार करें! 🏢✨

## 🚀 शुरुआत करें

इस नमूने के एजेंट प्रोसेस के भीतर चलते हैं। वे मॉडल इनफ़रेंस के लिए प्रोजेक्ट Responses API को कॉल करते हैं; वे Foundry में पंजीकृत एजेंट संस्करण नहीं हैं। पिन किए गए SDK पैकेज कुछ Responses और टूल प्रकारों को प्रायोगिक चिह्नित करते हैं; उदाहरण इन डायग्नोस्टिक्स के लिए स्पष्ट रूप से ऑप्ट इन करते हैं।

### आवश्यकताएँ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) या उच्चतर
- Responses-सक्षम मॉडल परिनियोजन और Microsoft Foundry प्रोजेक्ट वाली [Azure सदस्यता](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` से साइन इन करें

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

या dotnet CLI का उपयोग करके:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

पूरा कोड देखने के लिए [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) देखें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->