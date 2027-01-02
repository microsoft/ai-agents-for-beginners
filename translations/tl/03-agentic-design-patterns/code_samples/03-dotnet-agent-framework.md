# 🎨 Mga Pattern ng Disenyong Agentic gamit ang Microsoft Foundry (Responses API) (.NET)

## 📋 Mga Layunin sa Pagkatuto

Ipinapakita ng halimbawang ito ang mga pattern ng disenyo para sa enterprise na ginagamit sa pagbuo ng mga intelligent agent gamit ang Microsoft Agent Framework sa .NET at Microsoft Foundry (Responses API) integration. Matututuhan mo ang mga propesyonal na pattern at pamamaraang arkitektural na naghahanda sa mga agent para sa produksyon at ginagawa silang madaling panatilihin at palawakin.

### Mga Pattern ng Disenyo para sa Enterprise

- 🏭 **Factory Pattern**: Pamantayang paglikha ng agent gamit ang dependency injection
- 🔧 **Builder Pattern**: Madaling sundang configuration at pagse-set up ng agent
- 🧵 **Mga Pattern na Ligtas sa Thread**: Sabay-sabay na pamamahala ng mga pag-uusap
- 📋 **Repository Pattern**: Organisadong pamamahala ng mga tool at kakayahan

## 🎯 Mga Benepisyong Arkitektural na Tiyak sa .NET

### Mga Feature para sa Enterprise

- **Mahigpit na Pagta-type**: Pagpapatunay habang kino-compile at suporta sa IntelliSense
- **Dependency Injection**: Integrasyon sa built-in na DI container
- **Pamamahala ng Configuration**: Mga pattern na IConfiguration at Options
- **Async/Await**: Suporta para sa asynchronous programming bilang pangunahing kakayahan

### Mga Pattern na Handa para sa Produksyon

- **Integrasyon ng Pagla-log**: Suporta sa ILogger at structured logging
- **Mga Health Check**: Built-in na pagsubaybay at diagnostic
- **Pagpapatunay ng Configuration**: Mahigpit na pagta-type gamit ang mga data annotation
- **Pangangasiwa ng Error**: Organisadong pamamahala ng exception

## 🔧 Teknikal na Arkitektura

### Mga Pangunahing .NET Component

- **Microsoft.Extensions.AI**: Pinag-isang mga abstraction para sa serbisyo ng AI
- **Microsoft.Agents.AI**: Framework ng orkestrasyon ng agent para sa enterprise
- **Microsoft Foundry (Responses API)**: Mga pattern ng API client na may mataas na performance
- **Sistema ng Configuration**: Integrasyon sa appsettings.json at kapaligiran

### Pagpapatupad ng mga Pattern ng Disenyo

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Mga Ipinakitang Pattern para sa Enterprise

### 1. **Mga Pattern sa Paglikha**

- **Agent Factory**: Sentralisadong paglikha ng agent gamit ang pare-parehong configuration
- **Builder Pattern**: Fluent API para sa masalimuot na configuration ng agent
- **Singleton Pattern**: Pamamahala ng mga pinagsasaluhang resource at configuration
- **Dependency Injection**: Maluwag na pagkakaugnay at kakayahang masubukan

### 2. **Mga Pattern sa Pag-uugali**

- **Strategy Pattern**: Mga mapagpapalit na estratehiya sa pagpapatakbo ng tool
- **Command Pattern**: Mga operasyong agent na naka-encapsulate at may undo/redo
- **Observer Pattern**: Pamamahala sa lifecycle ng agent na batay sa event
- **Template Method**: Mga standardized na workflow sa pagpapatakbo ng agent

### 3. **Mga Pattern sa Estruktura**

- **Adapter Pattern**: Microsoft Foundry (Responses API) layer ng integrasyon
- **Decorator Pattern**: Pagpapahusay sa mga kakayahan ng agent
- **Facade Pattern**: Mga pinasimpleng interface para sa pakikipag-ugnayan sa agent
- **Proxy Pattern**: Lazy loading at pag-cache para sa performance

## 📚 Mga Prinsipyo ng Disenyo sa .NET

### Mga Prinsipyo ng SOLID

- **Iisang Responsibilidad**: May iisang malinaw na layunin ang bawat component
- **Bukas/Sarado**: Napapalawak nang hindi binabago
- **Pagpapalit ni Liskov**: Mga implementasyon ng tool na nakabatay sa interface
- **Paghihiwalay ng Interface**: Mga interface na nakatuon at magkakaugnay
- **Pagbaligtad ng Dependency**: Umasa sa mga abstraction, hindi sa mga konkretong implementasyon

### Malinis na Arkitektura

- **Layer ng Domain**: Mga pangunahing abstraction ng agent at tool
- **Layer ng Application**: Orkestrasyon at mga workflow ng agent
- **Layer ng Infrastructure**: Microsoft Foundry (Responses API) integrasyon at mga panlabas na serbisyo
- **Layer ng Presentation**: Pakikipag-ugnayan sa user at pag-format ng tugon

## 🔒 Mga Pagsasaalang-alang para sa Enterprise

### Seguridad

- **Pamamahala ng Credential**: Ligtas na pangangasiwa ng API key gamit ang IConfiguration
- **Pagpapatunay ng Input**: Mahigpit na pagta-type at pagpapatunay ng data annotation
- **Paglilinis ng Output**: Ligtas na pagproseso at pagsala ng mga tugon
- **Pagla-log ng Audit**: Komprehensibong pagsubaybay sa mga operasyon

### Performance

- **Mga Pattern ng Async**: Hindi humaharang na I/O na operasyon
- **Connection Pooling**: Mahusay na pamamahala ng HTTP client
- **Pag-cache**: Pag-cache ng tugon para sa mas mahusay na performance
- **Pamamahala ng Resource**: Wastong mga pattern ng pagtatapon at paglilinis

### Scalability

- **Kaligtasan sa Thread**: Suporta sa sabay-sabay na pagpapatakbo ng agent
- **Resource Pooling**: Mahusay na paggamit ng resource
- **Pamamahala ng Load**: Paglilimita sa rate at pangangasiwa ng backpressure
- **Pagsubaybay**: Mga sukatan ng performance at mga health check

## 🚀 Pag-deploy sa Produksyon

- **Pamamahala ng Configuration**: Mga setting na partikular sa kapaligiran
- **Estratehiya sa Pagla-log**: Structured logging na may mga correlation ID
- **Pangangasiwa ng Error**: Pandaigdigang pangangasiwa ng exception na may wastong pagbawi
- **Pagsubaybay**: Mga insight sa application at mga counter ng performance
- **Pagsubok**: Mga pattern para sa unit test, integration test, at load test

Handa ka na bang bumuo ng mga intelligent agent na pang-enterprise gamit ang .NET? Magdisenyo tayo ng matibay na solusyon! 🏢✨

## 🚀 Pagsisimula

Tumatakbo sa loob ng proseso ang mga agent sa halimbawang ito. Tinatawag nila ang Responses API ng proyekto para sa inference ng modelo; hindi sila mga bersiyon ng agent na nakarehistro sa Foundry. Minamarkahan ng mga naka-pin na SDK package bilang experimental ang ilang uri ng Responses at tool; tahasang ina-enable ng mga halimbawa ang mga diagnostic na iyon.

### Mga Kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas bago
- Isang [subscription sa Azure](https://azure.microsoft.com/free/) na may proyekto sa Microsoft Foundry at deployment ng modelong may kakayahan sa Responses
- Ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — mag-sign in gamit ang `az login`

### Mga Kinakailangang Variable ng Kapaligiran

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