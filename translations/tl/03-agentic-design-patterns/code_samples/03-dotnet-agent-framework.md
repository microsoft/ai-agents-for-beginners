# 🎨 Mga Agentic Design Pattern gamit ang Microsoft Foundry (Responses API) (.NET)

## 📋 Mga Layunin sa Pag-aaral

Ipinapakita ng halimbawang ito ang mga design pattern na pang-enterprise para sa pagbuo ng mga matatalinong agent gamit ang Microsoft Agent Framework sa .NET, na may integrasyon sa Microsoft Foundry (Responses API). Matututuhan mo ang mga propesyonal na pattern at pamamaraang pang-arkitektura na naghahanda sa mga agent para sa production, at ginagawa silang madaling panatilihin at palakihin.

### Mga Design Pattern na Pang-enterprise

- 🏭 **Factory Pattern**: Istandardisa ang paggawa ng mga agent gamit ang dependency injection
- 🔧 **Builder Pattern**: Maayos na pag-configure at pagse-set up ng mga agent
- 🧵 **Mga Pattern na Ligtas sa Thread**: Pamamahala ng magkakasabay na pag-uusap
- 📋 **Repository Pattern**: Organisadong pamamahala ng mga tool at kakayahan

## 🎯 Mga Benepisyong Pang-arkitektura na Tiyak sa .NET

### Mga Feature para sa Enterprise

- **Mahigpit na Pagta-type**: Pagpapatunay sa oras ng pag-compile at suporta sa IntelliSense
- **Dependency Injection**: Integrasyon sa built-in na DI container
- **Pamamahala ng Configuration**: Mga pattern ng IConfiguration at Options
- **Async/Await**: Suporta sa asynchronous programming bilang pangunahing feature

### Mga Pattern na Handa para sa Production

- **Integrasyon sa Pagla-log**: Suporta sa ILogger at structured logging
- **Mga Health Check**: Built-in na pagsubaybay at diagnostic
- **Pagpapatunay ng Configuration**: Mahigpit na pagta-type gamit ang mga data annotation
- **Paghawak sa Error**: Organisadong pamamahala ng exception

## 🔧 Teknikal na Arkitektura

### Mga Pangunahing .NET Component

- **Microsoft.Extensions.AI**: Pinag-isang mga abstraction para sa serbisyo ng AI
- **Microsoft.Agents.AI**: Framework na pang-enterprise para sa orkestrasyon ng agent
- **Microsoft Foundry (Responses API)**: Mga pattern ng API client na may mataas na performance
- **Sistema ng Configuration**: Integrasyon sa appsettings.json at mga environment

### Pagpapatupad ng mga Design Pattern

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Mga Ipinapakitang Pattern na Pang-enterprise

### 1. **Mga Pattern sa Paglikha**

- **Agent Factory**: Sentralisadong paggawa ng mga agent na may pare-parehong configuration
- **Builder Pattern**: Fluent API para sa masalimuot na configuration ng agent
- **Singleton Pattern**: Pamamahala ng mga pinagsasaluhang resource at configuration
- **Dependency Injection**: Maluwag na pag-uugnay at kakayahang masubukan

### 2. **Mga Pattern sa Pag-uugali**

- **Strategy Pattern**: Mapagpapalit na mga estratehiya sa pagpapatakbo ng tool
- **Command Pattern**: Naka-encapsulate na mga operasyon ng agent na may undo/redo
- **Observer Pattern**: Pamamahala sa lifecycle ng agent na pinapagana ng event
- **Template Method**: Istandardisadong mga workflow sa pagpapatakbo ng agent

### 3. **Mga Pattern sa Estruktura**

- **Adapter Pattern**: Layer ng integrasyon para sa Microsoft Foundry (Responses API)
- **Decorator Pattern**: Pagpapahusay sa kakayahan ng agent
- **Facade Pattern**: Pinapasimpleng mga interface para sa pakikipag-ugnayan sa agent
- **Proxy Pattern**: Lazy loading at pag-cache para sa performance

## 📚 Mga Prinsipyo sa Disenyo ng .NET

### Mga Prinsipyo ng SOLID

- **Iisang Responsibilidad**: May iisang malinaw na layunin ang bawat component
- **Bukas/Sarado**: Napapalawak nang hindi binabago
- **Pagpapalit ni Liskov**: Mga pagpapatupad ng tool na nakabatay sa interface
- **Paghihiwalay ng Interface**: Mga nakatuon at magkakaugnay na interface
- **Pagbabaligtad ng Dependency**: Umasa sa mga abstraction, hindi sa mga konkretong implementasyon

### Malinis na Arkitektura

- **Layer ng Domain**: Mga pangunahing abstraction ng agent at tool
- **Layer ng Application**: Orkestrasyon at mga workflow ng agent
- **Layer ng Infrastructure**: Integrasyon sa Microsoft Foundry (Responses API) at mga panlabas na serbisyo
- **Layer ng Presentation**: Pakikipag-ugnayan sa user at pag-format ng tugon

## 🔒 Mga Pagsasaalang-alang para sa Enterprise

### Seguridad

- **Pamamahala ng Kredensyal**: Ligtas na pangangasiwa ng API key gamit ang IConfiguration
- **Pagpapatunay ng Input**: Mahigpit na pagta-type at pagpapatunay gamit ang data annotation
- **Paglilinis ng Output**: Ligtas na pagproseso at pagsala ng tugon
- **Audit Logging**: Komprehensibong pagsubaybay sa mga operasyon

### Performance

- **Mga Async Pattern**: Mga operasyong I/O na hindi humaharang
- **Connection Pooling**: Mahusay na pamamahala ng HTTP client
- **Pag-cache**: Pag-cache ng tugon para mapahusay ang performance
- **Pamamahala ng Resource**: Tamang mga pattern sa pagtatapon at paglilinis

### Kakayahang Palakihin

- **Kaligtasan ng Thread**: Suporta sa sabayang pagpapatakbo ng agent
- **Resource Pooling**: Mahusay na paggamit ng mga resource
- **Pamamahala ng Load**: Paghawak sa rate limiting at backpressure
- **Pagsubaybay**: Mga sukatan ng performance at mga health check

## 🚀 Pag-deploy sa Production

- **Pamamahala ng Configuration**: Mga setting na partikular sa environment
- **Estratehiya sa Pagla-log**: Structured logging na may mga correlation ID
- **Paghawak sa Error**: Pandaigdigang paghawak sa exception na may wastong pagbawi
- **Pagsubaybay**: Mga insight ng application at mga counter ng performance
- **Pagsubok**: Mga pattern para sa unit test, integration test, at load test

Handa ka na bang bumuo ng mga matatalinong agent na pang-enterprise gamit ang .NET? Magdisenyo tayo ng isang matatag na sistema! 🏢✨

## 🚀 Pagsisimula

Tumatakbo sa loob ng proseso ang mga agent sa halimbawang ito. Tumatawag sila sa Responses API ng proyekto para sa model inference; hindi sila mga rehistradong bersyon ng agent sa Foundry. Minamarkahan ng mga naka-pin na SDK package na experimental ang ilang uri ng Responses at tool; tahasang pinipili ng mga halimbawa na sumali sa mga diagnostic na iyon.

### Mga Kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas mataas
- Isang [Azure subscription](https://azure.microsoft.com/free/) na may proyekto sa Microsoft Foundry at deployment ng modelong sumusuporta sa Responses
- Ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — mag-sign in gamit ang `az login`

### Mga Kinakailangang Environment Variable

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

### Sample Code

Para patakbuhin ang halimbawa ng code,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

O gamit ang dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Tingnan ang [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) para sa kumpletong code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->