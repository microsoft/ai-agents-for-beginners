# 🔍 Paggalugad sa Microsoft Agent Framework - Pangunahing Ahente (.NET)

## 📋 Mga Layunin sa Pagkatuto

Sinusuri ng halimbawang ito ang mga pangunahing konsepto ng Microsoft Agent Framework sa pamamagitan ng isang payak na implementasyon ng ahente sa .NET. Matututuhan mo ang mga pangunahing padron ng ahente at mauunawaan kung paano gumagana ang mga matatalinong ahente sa likod ng mga eksena gamit ang C# at ang .NET ecosystem.

### Mga Matutuklasan Mo

- 🏗️ **Arkitektura ng Ahente**: Pag-unawa sa pangunahing istruktura ng mga AI agent sa .NET
- 🛠️ **Pagsasama ng Mga Tool**: Kung paano gumagamit ang mga ahente ng mga panlabas na function upang palawakin ang mga kakayahan  
- 💬 **Daloy ng Pag-uusap**: Pamamahala ng mga pag-uusap na may maraming palitan at konteksto gamit ang pamamahala ng session
- 🔧 **Mga Padron ng Configuration**: Mga pinakamahusay na kasanayan sa pag-set up at pamamahala ng ahente sa .NET

## 🎯 Mga Pangunahing Konseptong Saklaw

### Mga Prinsipyo ng Agentic Framework

- **Awtonomiya**: Kung paano gumagawa ang mga ahente ng mga independiyenteng desisyon gamit ang mga AI abstraction ng .NET
- **Reaktibidad**: Pagtugon sa mga pagbabago sa kapaligiran at mga input ng user
- **Pagkukusa**: Pagkilos batay sa mga layunin at konteksto
- **Kakayahang Makipag-ugnayan**: Pakikipag-ugnayan gamit ang natural na wika sa pamamagitan ng mga session ng ahente

### Mga Teknikal na Bahagi

- **AIAgent**: Pangunahing orkestrasyon ng ahente at pamamahala ng pag-uusap (.NET)
- **Mga Function ng Tool**: Pagpapalawak sa mga kakayahan ng ahente gamit ang mga pamamaraan at attribute ng C#
- **Pagsasama sa Microsoft Foundry**: Paggamit ng mga language model sa pamamagitan ng Microsoft Foundry Responses API
- **Ligtas na Configuration**: Pamamahala ng endpoint batay sa kapaligiran

## 🔧 Teknolohikal na Stack

### Mga Pangunahing Teknolohiya

- Microsoft Agent Framework (.NET)
- Pagsasama sa Microsoft Foundry (Responses API)
- Mga padron ng Azure.AI.Projects client
- Configuration batay sa kapaligiran mula sa kapaligiran ng proseso

### Mga Kakayahan ng Ahente

- Pag-unawa at pagbuo ng natural na wika
- Pagtawag ng function at paggamit ng tool gamit ang mga attribute ng C#
- Mga tugong may kamalayan sa konteksto gamit ang mga session ng pag-uusap
- Napapalawak na arkitektura gamit ang mga padron ng dependency injection

## 📚 Paghahambing ng mga Framework

Ipinakikita ng halimbawang ito ang paraan ng Microsoft Agent Framework kumpara sa iba pang mga agentic framework:

| Tampok | Microsoft Agent Framework | Iba Pang Mga Framework |
|---------|-------------------------|------------------|
| **Pagsasama** | Katutubong ecosystem ng Microsoft | Iba-iba ang compatibility |
| **Pagiging Payak** | Malinis at madaling maunawaang API | Madalas na komplikadong setup |
| **Napapalawak** | Madaling pagsasama ng tool | Nakadepende sa framework |
| **Handa para sa Enterprise** | Binuo para sa production | Nag-iiba-iba ayon sa framework |

## 🚀 Pagsisimula

Tumatakbo sa proseso ang mga ahente sa halimbawang ito. Tinatawag nila ang Responses API ng proyekto para sa inference ng modelo; hindi sila mga bersyon ng ahenteng nakarehistro sa Foundry. Minamarkahan ng mga naka-pin na SDK package bilang eksperimental ang ilang uri ng Responses at tool; tahasang pinipili ng mga halimbawa na payagan ang mga diagnostic na iyon.

### Mga Kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas bago
- Isang [subscription sa Azure](https://azure.microsoft.com/free/) na may proyekto sa Microsoft Foundry at deployment ng modelong sumusuporta sa Responses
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

Upang patakbuhin ang halimbawa ng code,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

O gamit ang dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Tingnan ang [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) para sa kumpletong code.

## 🎓 Mga Pangunahing Aral

1. **Arkitektura ng Ahente**: Nagbibigay ang Microsoft Agent Framework ng malinis at ligtas sa uri na paraan upang bumuo ng mga AI agent sa .NET
2. **Pagsasama ng Mga Tool**: Nagiging mga available na tool ng ahente ang mga function na nilagyan ng mga attribute na `[Description]`
3. **Konteksto ng Pag-uusap**: Nagbibigay-daan ang pamamahala ng session sa mga pag-uusap na may maraming palitan at ganap na kamalayan sa konteksto
4. **Pamamahala ng Configuration**: Sumusunod sa mga pinakamahusay na kasanayan ng .NET ang mga environment variable at ligtas na pangangasiwa ng mga kredensyal
5. **Microsoft Foundry Responses API**: Ginagamit ng ahente ang Microsoft Foundry Responses API sa pamamagitan ng Azure.AI.Projects SDK

## 🔗 Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Mga SDK ng Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Mga Single File App ng .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->