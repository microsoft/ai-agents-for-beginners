# 🔍 Paggalugad sa Microsoft Agent Framework - Pangunahing Agent (.NET)

## 📋 Mga Layunin sa Pag-aaral

Sinusuri ng halimbawang ito ang mga pangunahing konsepto ng Microsoft Agent Framework sa pamamagitan ng pagpapatupad ng isang pangunahing agent sa .NET. Matututuhan mo ang mahahalagang pattern ng agent at mauunawaan kung paano gumagana ang mga matatalinong agent sa likod ng mga eksena gamit ang C# at ang .NET ecosystem.

### Mga Matutuklasan Mo

- 🏗️ **Arkitektura ng Agent**: Pag-unawa sa pangunahing istruktura ng mga AI agent sa .NET
- 🛠️ **Pagsasama ng Tool**: Kung paano gumagamit ang mga agent ng mga panlabas na function upang palawakin ang mga kakayahan  
- 💬 **Daloy ng Pag-uusap**: Pamamahala ng mga pag-uusap na may maraming palitan at konteksto gamit ang pamamahala ng session
- 🔧 **Mga Pattern ng Configuration**: Mga pinakamahuhusay na kagawian sa pag-set up at pamamahala ng agent sa .NET

## 🎯 Mga Pangunahing Konseptong Tinalakay

### Mga Prinsipyo ng Agentic Framework

- **Awtonomiya**: Kung paano nakagagawa ng mga independiyenteng desisyon ang mga agent gamit ang mga abstraksiyon ng .NET AI
- **Reaktibidad**: Pagtugon sa mga pagbabago sa kapaligiran at mga input ng user
- **Pagkilos nang maagap**: Pagkukusa batay sa mga layunin at konteksto
- **Kakayahang Panlipunan**: Pakikipag-ugnayan sa pamamagitan ng natural na wika gamit ang mga session ng agent

### Mga Teknikal na Bahagi

- **AIAgent**: Pangunahing orkestrasyon ng agent at pamamahala ng pag-uusap (.NET)
- **Mga Function ng Tool**: Pagpapalawak sa mga kakayahan ng agent gamit ang mga method at katangian ng C# at mga attribute
- **Pagsasama sa Microsoft Foundry**: Paggamit ng mga language model sa pamamagitan ng Microsoft Foundry Responses API
- **Ligtas na Configuration**: Pamamahala ng endpoint batay sa environment

## 🔧 Teknolohikal na Stack

### Mga Pangunahing Teknolohiya

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) pagsasama
- Mga pattern ng Azure.AI.Projects client
- Configuration na nakabatay sa environment mula sa kapaligiran ng proseso

### Mga Kakayahan ng Agent

- Pag-unawa at pagbuo ng natural na wika
- Pagtawag ng function at paggamit ng tool gamit ang mga katangian ng C# mga attribute
- Mga tugong may kamalayan sa konteksto gamit ang mga session ng pag-uusap
- Napapalawak na arkitektura gamit ang mga pattern ng dependency injection

## 📚 Paghahambing ng mga Framework

Ipinakikita ng halimbawang ito ang paraan ng Microsoft Agent Framework kumpara sa iba pang agentic framework:

| Tampok | Microsoft Agent Framework | Iba pang Framework |
|---------|-------------------------|------------------|
| **Pagsasama** | Likas na bahagi ng Microsoft ecosystem | Iba-ibang antas ng pagiging tugma |
| **Pagiging simple** | Malinis at madaling maunawaang API | Madalas na masalimuot ang pag-set up |
| **Napapalawak** | Madaling pagsasama ng tool | Nakadepende sa framework |
| **Handa para sa Enterprise** | Ginawa para sa production | Nag-iiba depende sa framework |

## 🚀 Pagsisimula

Tumatakbo sa loob ng proseso ang mga agent sa halimbawang ito. Tinatawag nila ang project Responses API para sa inference ng modelo; hindi sila mga bersiyon ng agent na nakarehistro sa Foundry. Minamarkahan ng mga naka-pin na SDK package na experimental ang ilang uri ng Responses at tool; tahasang pinipili ng mga halimbawa na tanggapin ang mga diagnostic na iyon.

### Mga Kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas bago
- Isang [Azure subscription](https://azure.microsoft.com/free/) na may proyektong Microsoft Foundry at deployment ng modelong sumusuporta sa Responses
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

O gamit ang dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Tingnan ang [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) para sa buong code.

## 🎓 Mga Pangunahing Aral

1. **Arkitektura ng Agent**: Nagbibigay ang Microsoft Agent Framework ng malinis at type-safe na paraan sa pagbuo ng mga AI agent sa .NET
2. **Pagsasama ng Tool**: Nagiging available na mga tool para sa agent ang mga function na nilagyan ng `[Description]` mga attribute
3. **Konteksto ng Pag-uusap**: Nagbibigay-daan ang pamamahala ng session sa mga pag-uusap na may maraming palitan at ganap na kamalayan sa konteksto
4. **Pamamahala ng Configuration**: Sumusunod sa mga pinakamahuhusay na kagawian ng .NET ang mga environment variable at ligtas na pangangasiwa ng mga kredensyal
5. **Microsoft Foundry Responses API**: Ginagamit ng agent ang Microsoft Foundry Responses API sa pamamagitan ng Azure.AI.Projects SDK

## 🔗 Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Mga SDK ng Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->