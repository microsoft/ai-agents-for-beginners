# 🔍 Microsoft Agent Framework को अन्वेषण — आधारभूत एजेन्ट (.NET)

## 📋 सिकाइका उद्देश्यहरू

यो उदाहरणले .NET मा आधारभूत एजेन्ट कार्यान्वयनमार्फत Microsoft Agent Framework का मूलभूत अवधारणाहरूको अन्वेषण गर्छ। तपाईंले मुख्य एजेन्टिक ढाँचाहरू सिक्नुहुनेछ र C प्रयोग गरेर बुद्धिमान एजेन्टहरू भित्री रूपमा कसरी काम गर्छन् भन्ने बुझ्नुहुनेछ# र .NET इकोसिस्टमबारे जान्नुहुनेछ।

### तपाईंले के पत्ता लगाउनुहुनेछ

- 🏗️ **एजेन्ट आर्किटेक्चर**: .NET मा AI एजेन्टहरूको आधारभूत संरचना बुझ्दै
- 🛠️ **उपकरण एकीकरण**: एजेन्टहरूले आफ्नो क्षमता विस्तार गर्न बाह्य प्रकार्यहरू कसरी प्रयोग गर्छन्  
- 💬 **संवाद प्रवाह**: सत्र व्यवस्थापनमार्फत बहु-चरणीय संवाद र सन्दर्भ व्यवस्थापन
- 🔧 **कन्फिगरेसनका ढाँचाहरू**: .NET मा एजेन्टहरू सेटअप र व्यवस्थापन गर्ने उत्तम अभ्यासहरू

## 🎯 समेटिएका मुख्य अवधारणाहरू

### एजेन्टिक फ्रेमवर्कका सिद्धान्तहरू

- **स्वायत्तता**: .NET AI अमूर्तीकरणहरू प्रयोग गरेर एजेन्टहरूले कसरी स्वतन्त्र निर्णय लिन्छन्
- **प्रतिक्रियाशीलता**: वातावरणीय परिवर्तन र प्रयोगकर्ताका इनपुटमा प्रतिक्रिया दिने
- **सक्रियता**: लक्ष्य र सन्दर्भका आधारमा अग्रसर हुने
- **सामाजिक क्षमता**: एजेन्ट सत्रहरूमार्फत प्राकृतिक भाषामा अन्तरक्रिया गर्ने

### प्राविधिक अवयवहरू

- **AIAgent**: मुख्य एजेन्ट संयोजन र संवाद व्यवस्थापन (.NET)
- **उपकरणका प्रकार्यहरू**: एजेन्टको क्षमता विस्तार गर्ने C# विधि र विशेषताहरू
- **Microsoft Foundry एकीकरण**: Microsoft Foundry Responses API मार्फत भाषा मोडेलहरूको उपयोग
- **सुरक्षित कन्फिगरेसन**: वातावरणमा आधारित एन्डपोइन्ट व्यवस्थापन

## 🔧 प्राविधिक स्ट्याक

### मुख्य प्रविधिहरू

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) एकीकरण
- Azure.AI.Projects क्लाइन्टका ढाँचाहरू
- प्रक्रियाको वातावरणबाट वातावरणमा आधारित कन्फिगरेसन

### एजेन्टका क्षमताहरू

- प्राकृतिक भाषा बुझ्ने र उत्पन्न गर्ने
- C प्रयोग गरी प्रकार्य आह्वान र उपकरणको प्रयोग# विशेषताहरू
- संवाद सत्रहरूमार्फत सन्दर्भ-सचेत प्रतिक्रियाहरू
- निर्भरता इन्जेक्सनका ढाँचाहरूसहित विस्तार गर्न सकिने आर्किटेक्चर

## 📚 फ्रेमवर्क तुलना

यस उदाहरणले Microsoft Agent Framework को दृष्टिकोणलाई अन्य एजेन्टिक फ्रेमवर्कहरूसँग तुलना गरेर देखाउँछ:

| विशेषता | Microsoft Agent Framework | अन्य फ्रेमवर्कहरू |
|---------|-------------------------|------------------|
| **एकीकरण** | Microsoft इकोसिस्टममा स्वाभाविक रूपमा एकीकृत | विभिन्न स्तरको अनुकूलता |
| **सरलता** | स्वच्छ र सहज API | प्रायः जटिल सेटअप |
| **विस्तारयोग्यता** | सजिलो उपकरण एकीकरण | फ्रेमवर्कमा निर्भर |
| **उद्यमका लागि तयार** | उत्पादनमा प्रयोग गर्न बनाइएको | फ्रेमवर्कअनुसार फरक हुन्छ |

## 🚀 सुरु गर्दै

यस नमुनाका एजेन्टहरू प्रक्रियाभित्रै चल्छन्। मोडेल इन्फरेन्सका लागि तिनीहरूले प्रोजेक्ट Responses API बोलाउँछन्; तिनीहरू Foundry मा दर्ता गरिएका एजेन्ट संस्करण होइनन्। पिन गरिएका SDK प्याकेजहरूले केही Responses र उपकरणका प्रकारहरूलाई प्रयोगात्मक भनेर चिनाउँछन्; उदाहरणहरूले ती डायग्नोस्टिक्समा स्पष्ट रूपमा सहमति जनाउँछन्।

### पूर्वापेक्षाहरू

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) वा सोभन्दा माथिको संस्करण
- एउटा [Azure सदस्यता](https://azure.microsoft.com/free/) Microsoft Foundry प्रोजेक्ट र Responses-समर्थित मोडेल डिप्लोयमेन्टसहित
- यो [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) प्रयोग गरेर साइन इन गर्नुहोस् `az login`

### आवश्यक वातावरणीय चरहरू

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

कोडको उदाहरण चलाउन,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

वा dotnet CLI प्रयोग गरेर:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

हेर्नुहोस् [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) पूरा कोडका लागि।

## 🎓 मुख्य सिकाइहरू

1. **एजेन्ट आर्किटेक्चर**: Microsoft Agent Framework ले .NET मा AI एजेन्टहरू निर्माण गर्न स्वच्छ र प्रकार-सुरक्षित तरिका प्रदान गर्छ
2. **उपकरण एकीकरण**: यसले सजिएका प्रकार्यहरू `[Description]` विशेषताहरू एजेन्टका लागि उपलब्ध उपकरण बन्छन्
3. **संवादको सन्दर्भ**: सत्र व्यवस्थापनले पूर्ण सन्दर्भ-बोधसहित बहु-चरणीय संवाद सम्भव बनाउँछ
4. **कन्फिगरेसन व्यवस्थापन**: वातावरणीय चर र सुरक्षित प्रमाणपत्र व्यवस्थापनले .NET का उत्तम अभ्यासहरू पालना गर्छन्
5. **Microsoft Foundry Responses API**: एजेन्टले Azure.AI.Projects SDK मार्फत Microsoft Foundry Responses API प्रयोग गर्छ

## 🔗 थप स्रोतहरू

- [Microsoft Agent Framework का कागजातहरू](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK हरू](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->