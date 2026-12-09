# 🔍 Microsoft Agent Framework को अन्वेषण - आधारभूत एजेन्ट (.NET)

## 📋 सिकाइका उद्देश्यहरू

यो उदाहरणले .NET मा आधारभूत एजेन्ट कार्यान्वयनमार्फत Microsoft Agent Framework का मूलभूत अवधारणाहरूको अन्वेषण गर्छ। तपाईंले एजेन्टिकका मुख्य ढाँचाहरू सिक्नुहुनेछ र C# तथा .NET इकोसिस्टम प्रयोग गरेर बुद्धिमान एजेन्टहरू भित्री रूपमा कसरी काम गर्छन् भन्ने बुझ्नुहुनेछ।

### तपाईंले के कुरा पत्ता लगाउनुहुनेछ

- 🏗️ **एजेन्ट संरचना**: .NET मा AI एजेन्टहरूको आधारभूत संरचना बुझ्ने
- 🛠️ **उपकरण एकीकरण**: एजेन्टहरूले आफ्ना क्षमता विस्तार गर्न बाह्य प्रकार्यहरू कसरी प्रयोग गर्छन्  
- 💬 **संवाद प्रवाह**: सत्र व्यवस्थापनमार्फत बहु-चरणीय संवाद र सन्दर्भ व्यवस्थापन गर्ने
- 🔧 **कन्फिगरेसनका ढाँचाहरू**: .NET मा एजेन्ट सेटअप र व्यवस्थापनका उत्कृष्ट अभ्यासहरू

## 🎯 समेटिएका मुख्य अवधारणाहरू

### एजेन्टिक फ्रेमवर्कका सिद्धान्तहरू

- **स्वायत्तता**: .NET AI एब्स्ट्र्याक्सनहरू प्रयोग गरी एजेन्टहरूले स्वतन्त्र निर्णय कसरी गर्छन्
- **प्रतिक्रियाशीलता**: वातावरणीय परिवर्तन र प्रयोगकर्ताका इनपुटहरूमा प्रतिक्रिया जनाउने
- **सक्रियता**: लक्ष्य र सन्दर्भका आधारमा पहल गर्ने
- **सामाजिक क्षमता**: एजेन्ट सत्रहरूमार्फत प्राकृतिक भाषामा अन्तरक्रिया गर्ने

### प्राविधिक अवयवहरू

- **AIAgent**: मुख्य एजेन्ट संयोजन र संवाद व्यवस्थापन (.NET)
- **उपकरण प्रकार्यहरू**: C# मेथड र एट्रिब्युटमार्फत एजेन्टका क्षमताहरू विस्तार गर्ने
- **Microsoft Foundry एकीकरण**: Microsoft Foundry Responses API मार्फत भाषा मोडेलहरूको उपयोग गर्ने
- **सुरक्षित कन्फिगरेसन**: वातावरणमा आधारित एन्डपोइन्ट व्यवस्थापन

## 🔧 प्राविधिक स्ट्याक

### मुख्य प्रविधिहरू

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) एकीकरण
- Azure.AI.Projects क्लाइन्ट ढाँचाहरू
- प्रक्रिया वातावरणबाट वातावरणमा आधारित कन्फिगरेसन

### एजेन्टका क्षमताहरू

- प्राकृतिक भाषा बुझ्ने र उत्पन्न गर्ने
- C# एट्रिब्युटमार्फत फङ्सन कल गर्ने र उपकरणहरू प्रयोग गर्ने
- संवाद सत्रमार्फत सन्दर्भ-सचेत प्रतिक्रियाहरू
- डिपेन्डेन्सी इन्जेक्सन ढाँचासहित विस्तार गर्न मिल्ने संरचना

## 📚 फ्रेमवर्कहरूको तुलना

यो उदाहरणले अन्य एजेन्टिक फ्रेमवर्कहरूको तुलनामा Microsoft Agent Framework को दृष्टिकोण देखाउँछ:

| सुविधा | Microsoft Agent Framework | अन्य फ्रेमवर्कहरू |
|---------|-------------------------|------------------|
| **एकीकरण** | Microsoft इकोसिस्टमसँग स्वाभाविक एकीकरण | विभिन्न अनुकूलता |
| **सरलता** | सफा, सहज API | प्रायः जटिल सेटअप |
| **विस्तारयोग्यता** | सजिलो उपकरण एकीकरण | फ्रेमवर्कमा निर्भर |
| **उद्यमका लागि तयार** | उत्पादन प्रयोगका लागि निर्मित | फ्रेमवर्कअनुसार फरक |

## 🚀 सुरु गर्दै

यस नमुनाका एजेन्टहरू प्रक्रियाभित्रै चल्छन्। तिनीहरूले मोडेल इन्फरेन्सका लागि प्रोजेक्ट Responses API कल गर्छन्; तिनीहरू Foundry मा दर्ता गरिएका एजेन्ट संस्करण होइनन्। पिन गरिएका SDK प्याकेजहरूमा केही Responses र उपकरण प्रकारहरूलाई प्रयोगात्मक भनेर चिनाइएको छ; उदाहरणहरूले ती डायग्नोस्टिक्समा स्पष्ट रूपमा सहमति जनाउँछन्।

### पूर्वापेक्षाहरू

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) वा सोभन्दा माथिल्लो संस्करण
- Responses-सक्षम मोडेल डिप्लोयमेन्टसहितको Microsoft Foundry प्रोजेक्ट भएको [Azure सदस्यता](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` प्रयोग गरी साइन इन गर्नुहोस्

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

कोड उदाहरण चलाउन,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

वा dotnet CLI प्रयोग गरेर:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

पूरा कोडका लागि [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) हेर्नुहोस्।

## 🎓 मुख्य निष्कर्षहरू

1. **एजेन्ट संरचना**: Microsoft Agent Framework ले .NET मा AI एजेन्टहरू निर्माण गर्न सफा, प्रकार-सुरक्षित दृष्टिकोण प्रदान गर्छ
2. **उपकरण एकीकरण**: `[Description]` एट्रिब्युटले सजाइएका प्रकार्यहरू एजेन्टका लागि उपलब्ध उपकरण बन्छन्
3. **संवाद सन्दर्भ**: सत्र व्यवस्थापनले पूर्ण सन्दर्भ सचेततासहित बहु-चरणीय संवादहरू सम्भव बनाउँछ
4. **कन्फिगरेसन व्यवस्थापन**: वातावरणीय चर र सुरक्षित प्रमाणपत्र व्यवस्थापनले .NET का उत्कृष्ट अभ्यासहरू पालना गर्छन्
5. **Microsoft Foundry Responses API**: एजेन्टले Azure.AI.Projects SDK मार्फत Microsoft Foundry Responses API प्रयोग गर्छ

## 🔗 थप स्रोतहरू

- [Microsoft Agent Framework का दस्तावेजहरू](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK हरू](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET एकल-फाइल एपहरू](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->