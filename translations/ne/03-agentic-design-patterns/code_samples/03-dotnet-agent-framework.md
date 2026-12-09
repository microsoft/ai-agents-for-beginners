# 🎨 Microsoft Foundry (Responses API) सँग Agentic Design Patterns (.NET)

## 📋 सिकाइका उद्देश्यहरू

यस उदाहरणले Microsoft Foundry (Responses API) एकीकरणसहित .NET मा Microsoft Agent Framework प्रयोग गरेर बुद्धिमान एजेन्टहरू निर्माण गर्नका लागि उद्यम-स्तरीय डिजाइन ढाँचाहरू देखाउँछ। तपाईंले एजेन्टहरूलाई उत्पादनका लागि तयार, मर्मतयोग्य र विस्तारयोग्य बनाउने व्यावसायिक ढाँचा र वास्तुकलासम्बन्धी दृष्टिकोणहरू सिक्नुहुनेछ।

### उद्यम डिजाइन ढाँचाहरू

- 🏭 **Factory Pattern**: निर्भरता इन्जेक्सनसहित मानकीकृत एजेन्ट सिर्जना
- 🔧 **Builder Pattern**: सहज एजेन्ट कन्फिगरेसन र सेटअप
- 🧵 **Thread-Safe Patterns**: समवर्ती कुराकानी व्यवस्थापन
- 📋 **Repository Pattern**: व्यवस्थित टुल र क्षमता व्यवस्थापन

## 🎯 .NET-विशिष्ट वास्तुकलाका फाइदाहरू

### उद्यम सुविधाहरू

- **Strong Typing**: कम्पाइल-समय प्रमाणीकरण र IntelliSense समर्थन
- **Dependency Injection**: निर्मित DI कन्टेनर एकीकरण
- **Configuration Management**: IConfiguration र Options ढाँचाहरू
- **Async/Await**: एसिन्क्रोनस प्रोग्रामिङका लागि प्रथम-स्तरीय समर्थन

### उत्पादनका लागि तयार ढाँचाहरू

- **Logging Integration**: ILogger र संरचित लगिङ समर्थन
- **Health Checks**: निर्मित निगरानी र निदान
- **Configuration Validation**: डेटा एनोटेसनसहित Strong typing
- **Error Handling**: संरचित अपवाद व्यवस्थापन

## 🔧 प्राविधिक वास्तुकला

### मुख्य .NET कम्पोनेन्टहरू

- **Microsoft.Extensions.AI**: एकीकृत AI सेवा अमूर्तीकरणहरू
- **Microsoft.Agents.AI**: उद्यम एजेन्ट संयोजन फ्रेमवर्क
- **Microsoft Foundry (Responses API)**: उच्च-प्रदर्शन API क्लाइन्ट ढाँचाहरू
- **Configuration System**: appsettings.json र वातावरण एकीकरण

### डिजाइन ढाँचाको कार्यान्वयन

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ देखाइएका उद्यम ढाँचाहरू

### 1. **सृजनात्मक ढाँचाहरू**

- **Agent Factory**: एकरूप कन्फिगरेसनसहित केन्द्रीकृत एजेन्ट सिर्जना
- **Builder Pattern**: जटिल एजेन्ट कन्फिगरेसनका लागि सहज API
- **Singleton Pattern**: साझा स्रोत र कन्फिगरेसन व्यवस्थापन
- **Dependency Injection**: न्यून युग्मन र परीक्षणयोग्यता

### 2. **व्यवहारगत ढाँचाहरू**

- **Strategy Pattern**: एकअर्काको ठाउँमा प्रयोग गर्न मिल्ने टुल कार्यान्वयन रणनीतिहरू
- **Command Pattern**: Undo/redo सुविधासहित समेटिएका एजेन्ट सञ्चालनहरू
- **Observer Pattern**: घटनाद्वारा सञ्चालित एजेन्ट जीवनचक्र व्यवस्थापन
- **Template Method**: मानकीकृत एजेन्ट कार्यान्वयन कार्यप्रवाहहरू

### 3. **संरचनात्मक ढाँचाहरू**

- **Adapter Pattern**: Microsoft Foundry (Responses API) एकीकरण तह
- **Decorator Pattern**: एजेन्ट क्षमतामा वृद्धि
- **Facade Pattern**: सरलीकृत एजेन्ट अन्तरक्रिया इन्टरफेसहरू
- **Proxy Pattern**: कार्यसम्पादनका लागि ढिलो लोडिङ र क्यासिङ

## 📚 .NET डिजाइन सिद्धान्तहरू

### SOLID सिद्धान्तहरू

- **Single Responsibility**: प्रत्येक कम्पोनेन्टको एउटा स्पष्ट उद्देश्य हुन्छ
- **Open/Closed**: परिमार्जन नगरी विस्तार गर्न सकिने
- **Liskov Substitution**: इन्टरफेसमा आधारित टुल कार्यान्वयनहरू
- **Interface Segregation**: केन्द्रित, सुसंगत इन्टरफेसहरू
- **Dependency Inversion**: ठोस कार्यान्वयनमा होइन, अमूर्तीकरणमा निर्भर रहने

### Clean Architecture

- **Domain Layer**: मुख्य एजेन्ट र टुल अमूर्तीकरणहरू
- **Application Layer**: एजेन्ट संयोजन र कार्यप्रवाहहरू
- **Infrastructure Layer**: Microsoft Foundry (Responses API) एकीकरण र बाह्य सेवाहरू
- **Presentation Layer**: प्रयोगकर्ता अन्तरक्रिया र प्रतिक्रियाको स्वरूप निर्धारण

## 🔒 उद्यमसम्बन्धी विचारहरू

### सुरक्षा

- **Credential Management**: IConfiguration प्रयोग गरेर API कुञ्जीको सुरक्षित व्यवस्थापन
- **Input Validation**: Strong typing र डेटा एनोटेसन प्रमाणीकरण
- **Output Sanitization**: सुरक्षित प्रतिक्रिया प्रशोधन र फिल्टरिङ
- **Audit Logging**: सञ्चालनहरूको व्यापक अभिलेख राख्ने

### कार्यसम्पादन

- **Async Patterns**: अवरोधरहित I/O सञ्चालनहरू
- **Connection Pooling**: प्रभावकारी HTTP क्लाइन्ट व्यवस्थापन
- **Caching**: कार्यसम्पादन सुधारका लागि प्रतिक्रिया क्यासिङ
- **Resource Management**: उचित डिस्पोजल र सफाइ ढाँचाहरू

### विस्तारयोग्यता

- **Thread Safety**: समवर्ती एजेन्ट कार्यान्वयन समर्थन
- **Resource Pooling**: प्रभावकारी स्रोत उपयोग
- **Load Management**: दर सीमा निर्धारण र ब्याकप्रेसर व्यवस्थापन
- **Monitoring**: कार्यसम्पादन मेट्रिक्स र स्वास्थ्य जाँचहरू

## 🚀 उत्पादनमा परिनियोजन

- **Configuration Management**: वातावरणअनुसारका सेटिङहरू
- **Logging Strategy**: सहसम्बन्ध ID सहित संरचित लगिङ
- **Error Handling**: उचित पुनर्प्राप्तिसहित विश्वव्यापी अपवाद व्यवस्थापन
- **Monitoring**: एप्लिकेसन इनसाइट्स र कार्यसम्पादन काउन्टरहरू
- **Testing**: युनिट परीक्षण, एकीकरण परीक्षण र लोड परीक्षणका ढाँचाहरू

.NET प्रयोग गरेर उद्यम-स्तरीय बुद्धिमान एजेन्टहरू निर्माण गर्न तयार हुनुहुन्छ? आउनुहोस्, बलियो वास्तुकला बनाऔँ! 🏢✨

## 🚀 सुरु गर्नुहोस्

यस नमुनाका एजेन्टहरू प्रक्रिया भित्रै चल्छन्। तिनीहरूले मोडेल इनफरेन्सका लागि प्रोजेक्टको Responses API कल गर्छन्; तिनीहरू Foundry मा दर्ता गरिएका एजेन्ट संस्करणहरू होइनन्। पिन गरिएका SDK प्याकेजहरूले केही Responses र tool प्रकारहरूलाई प्रयोगात्मकका रूपमा चिह्नित गर्छन्; उदाहरणहरूले ती निदानहरू स्पष्ट रूपमा स्वीकार गर्छन्।

### आवश्यकताहरू

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) वा सोभन्दा माथि
- Microsoft Foundry प्रोजेक्ट र Responses-सक्षम मोडेल डिप्लोयमेन्ट भएको [Azure सदस्यता](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` प्रयोग गरेर साइन इन गर्नुहोस्

### आवश्यक वातावरण भेरिएबलहरू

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

कोड उदाहरण चलाउन,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

वा dotnet CLI प्रयोग गरेर:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

पूरा कोडका लागि [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) हेर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->