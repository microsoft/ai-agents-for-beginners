# 🌍 AI Travel Agent gamit ang Microsoft Agent Framework (.NET)

## 📋 Pangkalahatang-ideya ng Sitwasyon

Ipinapakita ng halimbawang ito kung paano bumuo ng matalinong agent para sa pagpaplano ng biyahe gamit ang Microsoft Agent Framework para sa .NET. Awtomatikong makakagawa ang agent ng mga naka-personalize na itinerary para sa mga day trip sa mga random na destinasyon sa buong mundo.

### Mga Pangunahing Kakayahan:

- 🎲 **Pagpili ng Random na Destinasyon**: Gumagamit ng custom na tool upang pumili ng mga destinasyon para sa bakasyon
- 🗺️ **Matalinong Pagpaplano ng Biyahe**: Gumagawa ng mga detalyadong itinerary para sa bawat araw
- 🔄 **Pag-stream nang Real-Time**: Sumusuporta sa agarang tugon at mga tugong ini-stream
- 🛠️ **Pagsasama ng Custom na Tool**: Ipinapakita kung paano palawakin ang mga kakayahan ng agent

## 🔧 Teknikal na Arkitektura

### Mga Pangunahing Teknolohiya

- **Microsoft Agent Framework**: Pinakabagong implementasyon para sa .NET para sa pagbuo ng mga AI agent
- **Microsoft Foundry (Responses API)**: Gumagamit ng Microsoft Foundry Responses API para sa inference ng modelo
- **Azure Identity**: Ligtas na pag-sign in gamit ang `AzureCliCredential` (`az login`)
- **Ligtas na Configuration**: Pamamahala ng endpoint batay sa environment

### Mga Pangunahing Component

1. **AIAgent**: Ang pangunahing tagapag-ugnay ng agent na namamahala sa daloy ng pag-uusap
2. **Mga Custom na Tool**: `GetRandomDestination()` function na magagamit ng agent
3. **Responses Client**: Interface ng pag-uusap na nakabatay sa Microsoft Foundry Responses
4. **Suporta sa Pag-stream**: Mga kakayahan sa pagbuo ng tugon nang real-time

### Pattern ng Pagsasama

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Pagsisimula

Tumatakbo sa loob ng proseso ang mga agent sa halimbawang ito. Tinatawag nila ang Responses API ng proyekto para sa inference ng modelo; hindi sila mga bersyon ng agent na nakarehistro sa Foundry. Minamarkahan ng mga naka-pin na SDK package na eksperimental ang ilang uri ng Responses at tool; tahasang pinipili ng mga halimbawa na tanggapin ang mga diagnostic na iyon.

### Mga Kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas bago
- Isang [subscription sa Azure](https://azure.microsoft.com/free/) na may proyekto sa Microsoft Foundry at deployment ng modelong sumusuporta sa Responses
- Ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — mag-sign in gamit ang `az login`

### Mga Kinakailangang Variable ng Environment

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

### Sample na Code

Para patakbuhin ang halimbawa ng code,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

O gamit ang dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Tingnan ang [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) para sa kumpletong code.

## 🎓 Mga Pangunahing Aral

1. **Arkitektura ng Agent**: Nagbibigay ang Microsoft Agent Framework ng malinis at type-safe na paraan ng pagbuo ng mga AI agent sa .NET
2. **Pagsasama ng Tool**: Mga function na nilagyan ng dekorasyong `[Description]` attribute ay nagiging mga tool na magagamit ng agent
3. **Pamamahala ng Configuration**: Sumusunod sa pinakamahuhusay na kasanayan ng .NET ang paggamit ng mga variable ng environment at ligtas na pamamahala ng mga kredensyal
4. **Microsoft Foundry Responses API**: Ginagamit ng agent ang Microsoft Foundry Responses API sa pamamagitan ng Azure.AI.Projects SDK

## 🔗 Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Mga SDK ng Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Mga Single-File App ng .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->