# 🌍 Microsoft Agent Framework प्रयोग गरी AI यात्रा एजेन्ट (.NET)

## 📋 परिदृश्यको अवलोकन

यो उदाहरणले .NET का लागि Microsoft Agent Framework प्रयोग गरेर बुद्धिमान यात्रा योजना बनाउने एजेन्ट कसरी निर्माण गर्ने भनेर देखाउँछ। एजेन्टले संसारभरका अनियमित गन्तव्यहरूका लागि व्यक्तिगत दिनभरिको यात्रा योजना स्वतः तयार गर्न सक्छ।

### मुख्य क्षमताहरू:

- 🎲 **अनियमित गन्तव्य छनोट**: घुम्न जाने ठाउँ छान्न आफूअनुकूल उपकरण प्रयोग गर्छ
- 🗺️ **बुद्धिमान यात्रा योजना**: दिनैपिच्छेको विस्तृत यात्रा योजना बनाउँछ
- 🔄 **वास्तविक-समय स्ट्रिमिङ**: तत्काल र स्ट्रिमिङ दुवै प्रकारका प्रतिक्रियालाई समर्थन गर्छ
- 🛠️ **आफूअनुकूल उपकरण एकीकरण**: एजेन्टका क्षमताहरू कसरी विस्तार गर्ने भनेर देखाउँछ

## 🔧 प्राविधिक संरचना

### मुख्य प्रविधिहरू

- **Microsoft Agent Framework**: AI एजेन्ट विकासका लागि .NET को नवीनतम कार्यान्वयन
- **Microsoft Foundry (Responses API)**: मोडल अनुमानका लागि Microsoft Foundry Responses API प्रयोग गर्छ
- **Azure Identity**: यसद्वारा सुरक्षित साइन-इन `AzureCliCredential` (`az login`)
- **सुरक्षित कन्फिगरेसन**: वातावरणमा आधारित अन्तबिन्दु व्यवस्थापन

### मुख्य अवयवहरू

1. **AIAgent**: संवादको प्रवाह सम्हाल्ने मुख्य एजेन्ट संयोजक
2. **आफूअनुकूल उपकरणहरू**: `GetRandomDestination()` एजेन्टका लागि उपलब्ध प्रकार्य
3. **Responses क्लाइन्ट**: Microsoft Foundry Responses मा आधारित संवाद इन्टरफेस
4. **स्ट्रिमिङ समर्थन**: वास्तविक-समयमा प्रतिक्रिया तयार गर्ने क्षमता

### एकीकरण ढाँचा

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 सुरु गर्ने तरिका

यस नमुनाका एजेन्टहरू प्रक्रियाभित्रै चल्छन्। तिनले मोडेल अनुमानका लागि प्रोजेक्ट Responses API प्रयोग गर्छन्; Foundry मा दर्ता गरिएका एजेन्ट संस्करण भने होइनन्। पिन गरिएका SDK प्याकेजहरूले Responses र उपकरणका केही प्रकारहरूलाई प्रयोगात्मक भनेर चिनाउँछन्; उदाहरणहरूले ती निदान सन्देशहरूमा स्पष्ट रूपमा सहमति जनाउँछन्।

### पूर्वापेक्षाहरू

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) वा सोभन्दा माथिको
- एउटा [Azure सदस्यता](https://azure.microsoft.com/free/) जसमा Microsoft Foundry प्रोजेक्ट र Responses समर्थन गर्ने मोडेल डिप्लोयमेन्ट होस्
- यो [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — मार्फत साइन इन गर्नुहोस् `az login`

### आवश्यक वातावरणीय चलहरू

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

कोड उदाहरण चलाउन,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

वा dotnet CLI प्रयोग गरेर:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

हेर्नुहोस् [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) पूरा कोडका लागि।

## 🎓 मुख्य सिकाइहरू

1. **एजेन्ट संरचना**: Microsoft Agent Framework ले .NET मा AI एजेन्ट निर्माण गर्न सफा र प्रकार-सुरक्षित तरिका प्रदान गर्छ
2. **उपकरण एकीकरण**: यसले सजाइएका प्रकार्यहरू `[Description]` विशेषताहरू एजेन्टका लागि उपलब्ध उपकरण बन्छन्
3. **कन्फिगरेसन व्यवस्थापन**: वातावरणीय चलहरू र सुरक्षित प्रमाणपत्र व्यवस्थापनले .NET का उत्कृष्ट अभ्यासहरू पालना गर्छन्
4. **Microsoft Foundry Responses API**: एजेन्टले Azure.AI.Projects SDK मार्फत Microsoft Foundry Responses API प्रयोग गर्छ

## 🔗 थप स्रोतहरू

- [Microsoft Agent Framework दस्तावेज](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK हरू](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->