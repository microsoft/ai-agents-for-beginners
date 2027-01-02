# 🛠️ Masusing Paggamit ng Tool sa Microsoft Foundry (Responses API) (.NET)

## 📋 Mga Layunin sa Pagkatuto

Ipinapakita ng notebook na ito ang mga pattern ng integrasyon ng tool na pang-enterprise gamit ang Microsoft Agent Framework sa .NET at Microsoft Foundry (Responses API). Matututuhan mong bumuo ng mga sopistikadong ahente na may maraming espesyalisadong tool, gamit ang C#na may matibay na type system at mga feature ng .NET para sa enterprise.

### Mga Masusing Kakayahan ng Tool na Matututuhan Mo

- 🔧 **Arkitektura ng Maramihang Tool**: Pagbuo ng mga ahenteng may maraming espesyalisadong kakayahan
- 🎯 **Type-Safe na Pagpapatakbo ng Tool**: Paggamit sa C#na may beripikasyon sa oras ng pag-compile
- 📊 **Mga Pattern ng Tool para sa Enterprise**: Disenyo ng tool at pangangasiwa ng error na handa para sa produksyon
- 🔗 **Komposisyon ng Tool**: Pagsasama-sama ng mga tool para sa masalimuot na workflow ng negosyo

## 🎯 Mga Benepisyo ng Arkitektura ng Tool sa .NET

### Mga Feature ng Tool para sa Enterprise

- **Beripikasyon sa Oras ng Pag-compile**: Tinitiyak ng matibay na typing na tama ang mga parameter ng tool
- **Dependency Injection**: Integrasyon sa IoC container para sa pamamahala ng tool
- **Async/Mga Pattern ng Await**: Hindi humaharang na pagpapatakbo ng tool na may wastong pamamahala ng resource
- **Structured Logging**: Built-in na integrasyon ng logging para sa pagsubaybay sa pagpapatakbo ng tool

### Mga Pattern na Handa para sa Produksyon

- **Pangangasiwa ng Exception**: Komprehensibong pamamahala ng error gamit ang mga naka-type na exception
- **Pamamahala ng Resource**: Wastong mga pattern ng pagtatapon at pamamahala ng memory
- **Pagsubaybay sa Performance**: Mga built-in na sukatan at counter ng performance
- **Pamamahala ng Configuration**: Type-safe na configuration na may beripikasyon

## 🔧 Teknikal na Arkitektura

### Mga Pangunahing .NET Tool Component

- **Microsoft.Extensions.AI**: Pinag-isang abstraction layer para sa tool
- **Microsoft.Agents.AI**: Orkestrasyon ng tool na pang-enterprise
- **Microsoft Foundry (Responses API)**: API client na may mataas na performance at connection pooling

### Pipeline ng Pagpapatakbo ng Tool

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Mga Kategorya at Pattern ng Tool

### 1. **Mga Tool sa Pagproseso ng Data**

- **Pagpapatunay ng Input**: Matibay na typing gamit ang mga data annotation
- **Mga Operasyon sa Pagbabago**: Type-safe na conversion at pag-format ng data
- **Lohika ng Negosyo**: Mga tool sa pagkalkula at pagsusuri na partikular sa domain
- **Pag-format ng Output**: Pagbuo ng nakaayos na tugon

### 2. **Mga Tool sa Integrasyon** 

- **Mga Connector ng API**: Integrasyon sa serbisyong RESTful gamit ang HttpClient
- **Mga Tool sa Database**: Integrasyon sa Entity Framework para sa pag-access ng data
- **Mga Operasyon sa File**: Mga ligtas na operasyon sa file system na may beripikasyon
- **Mga Panlabas na Serbisyo**: Mga pattern ng integrasyon sa mga third-party na serbisyo

### 3. **Mga Utility Tool**

- **Pagproseso ng Teksto**: Mga utility para sa pagmamanipula at pag-format ng string
- **Mga Operasyon sa Petsa/Oras**: Mga pagkalkula ng petsa na umaayon sa kultura/at oras
- **Mga Kasangkapang Pangmatematika**: Mga kalkulasyong tumpak at mga operasyong estadistikal
- **Mga Tool sa Pagpapatunay**: Pagpapatunay ng mga tuntunin sa negosyo at beripikasyon ng data

Handa ka na bang bumuo ng mga ahenteng pang-enterprise na may makapangyarihan at type-safe na kakayahan sa paggamit ng tool sa .NET? Magdisenyo tayo ng mga solusyong pangpropesyonal! 🏢⚡

## 🚀 Pagsisimula

Tumatakbo sa loob ng proseso ang mga ahente sa halimbawang ito. Tinatawag nila ang Responses API ng proyekto para sa inference ng modelo; hindi sila mga bersiyon ng ahenteng nakarehistro sa Foundry. Minamarkahan ng mga naka-pin na SDK package bilang eksperimental ang ilang uri ng Responses at tool; tahasang pinapahintulutan ng mga halimbawa ang mga diagnostic na iyon.

### Mga Kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas bago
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

### Halimbawang Code

Para patakbuhin ang halimbawa ng code,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

O gamit ang dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Tingnan ang [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) para sa kumpletong code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->